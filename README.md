# Codex Playbook

Each project chooses a release. An ordinary clone of that project includes the instructions and skills it needs. There is no startup download or automatic update.

## Install or upgrade

Use Git and Python 3.9+ in a trusted checkout of this repository. Start with a clean target project. From this directory run the preview, then apply.

```sh
git fetch origin --tags
python playbook.py ../my-project v1.0.0
python playbook.py ../my-project v1.0.0 --apply
git -C ../my-project status --short
```

Review and commit the target's AGENTS.md, .agents/skills changes and codex-playbook.lock.json together. Check for ignored files. These copies are visible to anyone who can read the target, including in public repos. Start a fresh Codex session in the project.

Keep project instructions below the managed block. The installer preserves those instructions and refuses conflicting skill directories or edits to managed content. Review the diff after applying. Filesystem errors can leave partial changes. The lock records the tag, resolved commit and normalized content hashes. Only install trusted tags. A local tag is sufficient, independent of GitHub release status.

To upgrade one project, repeat with a newer tag in that project alone. To roll back, use a previous tag or revert the project's upgrade commit. Avoid duplicate user-level skills or conflicting global rules across machines. Keep personal defaults minimal.

## Develop a release

Edit rules.md and skills/ on a branch. Keep each skill self-contained in skills/<name>/SKILL.md. Update .codex-plugin/plugin.json to the intended version. Run python -m unittest and review the diff. After approval, commit, create a matching vX.Y.Z tag, push and publish the GitHub release. Never retarget published tags. Existing consumer projects stay unchanged.

## Plugin option

The Codex plugin manifest packages the three skills for a plugin loader. The installer is the per-project distribution method for both rules and skills. Avoid enabling the same skills globally alongside project copies.

- project-handoff prepares a concise checkpoint across chats.
- debug-integration traces client, API and job failures.
- review-changes checks patches and staged work for regressions.
