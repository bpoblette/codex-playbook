# Codex Playbook

Each project chooses a release. An ordinary clone of that project includes the instructions and skills it needs. There is no startup download or automatic update.

## Install or upgrade

Use Git and Python 3.9+ in a trusted checkout of this repository. Start with a clean target project. From this directory run the preview, then apply.

```sh
git fetch origin --tags
python playbook.py ../my-project v1.1.0
python playbook.py ../my-project v1.1.0 --apply
git -C ../my-project status --short
```

Review and commit the target's AGENTS.md, .agents/skills changes and codex-playbook.lock.json together. Check for ignored files. These copies are visible to anyone who can read the target, including in public repos. Start a fresh Codex session in the project.

Keep project instructions below the managed block. The installer preserves those instructions and refuses conflicting skill directories or edits to managed content. Review the diff after applying. Filesystem errors can leave partial changes. The lock records the tag, resolved commit and normalized content hashes. Only install trusted tags. A local tag is sufficient, independent of GitHub release status.

To upgrade one project, repeat with a newer tag in that project alone. To roll back, use a previous tag or revert the project's upgrade commit. Avoid duplicate user-level skills or conflicting global rules across machines. Keep personal defaults minimal.

## Develop a release

Edit rules.md and skills/ on a branch. Keep each skill self-contained in skills/<name>/SKILL.md. Update .codex-plugin/plugin.json to the intended version. Run python -m unittest and review the diff. After approval, commit, create a matching vX.Y.Z tag, push and publish the GitHub release. Never retarget published tags. Existing consumer projects stay unchanged.

## Plugin option

The Codex plugin manifest packages the skills for a plugin loader. The installer is the per-project distribution method for both rules and skills. Avoid enabling the same skills globally alongside project copies.

- project-handoff prepares a concise checkpoint across chats.
- debug-integration traces client, API and job failures.
- review-changes checks staging and commit contents.
- mr-pre-review checks each changed method, constant and block against repository conventions and functional evidence.

## Review and completion (v1.1.0)

The updated rules instruct Codex to run `$mr-pre-review` after implementing a plan, before submitting an MR or PR, and on requests such as "please review". These rules guide Codex during a session. They do not install a Git hook or hosted CI check.

Review stays read-only. Findings list a number, file and line, repository precedent or better alternative, and suggested change. "Fix findings 1 and 3" limits edits to those items. "Do the cleanup" authorizes one commit for the agreed fixes. Pushing requires a separate request.

Product and feature completion requires screenshots from actual use, including the visible outcome. For backend changes, capture the observed API, terminal or database result with sensitive data excluded. Passing specs alone is insufficient.
