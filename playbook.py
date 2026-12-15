"""Copy a released playbook into a Git project. Requires Python 3.9+ and Git."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

SOURCE = Path(__file__).resolve().parent
BEGIN = "<!-- codex-playbook start -->"
END = "<!-- codex-playbook end -->"
SKILL = r"skills/[a-z0-9]+(?:-[a-z0-9]+)*/SKILL\.md"


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args]).decode("utf-8").strip()


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def install(root, tag, apply=False):
    root = root.resolve()
    if root == SOURCE or Path(git(root, "rev-parse", "--show-toplevel")).resolve() != root:
        raise SystemExit("Choose the root of a different Git project.")
    if not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
        raise SystemExit("Use an explicit release tag such as v1.0.0.")
    commit = git(SOURCE, "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}")

    def read(path):
        return git(SOURCE, "show", f"{commit}:{path}").replace("\r\n", "\n") + "\n"

    if json.loads(read(".codex-plugin/plugin.json"))["version"] != tag[1:]:
        raise SystemExit("Tag and plugin version disagree.")
    files = git(SOURCE, "ls-tree", "-r", "--name-only", commit, "skills").splitlines()
    if not files or not all(re.fullmatch(SKILL, f) for f in files):
        raise SystemExit("Expected only simple skills/<name>/SKILL.md files.")
    skills = {".agents/" + f: read(f) for f in files}
    block = BEGIN + "\n" + read("rules.md") + END

    def safe(name):
        path = root / name
        if path.resolve() != path or path.is_symlink():
            raise SystemExit(f"Refusing redirected path: {path}")
        return path

    if safe("AGENTS.override.md").exists():
        raise SystemExit("Resolve AGENTS.override.md first. It takes precedence.")
    lock = safe("codex-playbook.lock.json")
    agents = safe("AGENTS.md")
    original = agents.read_bytes().decode("utf-8-sig") if agents.exists() else ""
    previous = {}
    if lock.exists():
        old = json.loads(lock.read_text(encoding="utf-8"))
        if old["tag"] == tag and old["commit"] != commit:
            raise SystemExit("Tag moved. Investigate before reinstalling.")
        previous = old["skills"]
        if original.count(BEGIN) != 1 or original.count(END) != 1:
            raise SystemExit("Missing or duplicate managed markers.")
        start = original.index(BEGIN)
        stop = original.index(END) + len(END)
        if digest(original[start:stop].replace("\r\n", "\n")) != old["rules"]:
            raise SystemExit("Managed rules were edited. Reconcile them first.")
        updated = original[:start] + block + original[stop:]
    else:
        if BEGIN in original or END in original:
            raise SystemExit("Managed rules exist without a lock file.")
        updated = block + "\n\n" + original
    if len(updated.encode()) > 32768:
        raise SystemExit("Combined instructions exceed 32 KiB. Shorten the file first.")
    for name, checksum in previous.items():
        if not re.fullmatch(r"\.agents/" + SKILL, name):
            raise SystemExit("Invalid skill path in lock.")
        path = safe(name)
        if not path.is_file() or digest(path.read_text(encoding="utf-8")) != checksum:
            raise SystemExit(f"Managed skill changed or missing: {name}")
    for name in skills.keys() - previous.keys():
        if safe(name).parent.exists():
            raise SystemExit(f"Existing skill directory: {name}")
    metadata = dict(tag=tag, commit=commit, rules=digest(block),
                    skills={name: digest(data) for name, data in skills.items()})
    pending = {agents: updated, **{safe(k): v for k, v in skills.items()},
               lock: json.dumps(metadata, indent=2) + "\n"}
    removed = [safe(k) for k in previous.keys() - skills.keys()]
    print(tag, commit, "apply" if apply else "preview")
    for path, data in pending.items():
        if path.exists() and path.read_text(encoding="utf-8") == data.replace("\r\n", "\n"):
            continue
        print("write", path.relative_to(root))
        if apply:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data.encode())
    for path in removed:
        print("remove", path.relative_to(root))
        if apply:
            path.unlink()
            if not any(path.parent.iterdir()):
                path.parent.rmdir()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("tag")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    install(args.project, args.tag, args.apply)
