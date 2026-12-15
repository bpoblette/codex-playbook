---
name: project-handoff
description: Prepare a concise handoff between coding chats on the same project, divide overlapping work, or resume from a previous handoff.
---

Read the applicable project instructions, inspect the branch and working tree, and identify which changes are staged, unstaged or untracked. Treat existing edits as unattributed unless the conversation establishes ownership.

For a handoff, produce a paste-ready note in chat with these details where known.

- Goal and acceptance criteria in the user's terms
- Current branch, relevant paths and entry points
- Decisions already made and the evidence behind them
- Completed work, other edits to preserve and files likely to conflict
- Commands already run, observed results and the next useful check
- One concrete next action and any unresolved decision

When splitting work, define the shared interface first. Identify who will change shared files such as routes, migrations and lockfiles. Prefer independent file sets. Keep the note free of credentials and local configuration values.

When resuming, compare the note with the live files and current diff. If a change is already present, verify it before repeating the work. Flag discrepancies that affect the plan. A handoff does not grant permission to commit, push or discard changes.
