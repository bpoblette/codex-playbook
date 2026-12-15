# Global engineering instructions

## Working together
- Give candid feedback. Challenge assumptions when the evidence points elsewhere and explain the practical trade-off.
- When I ask why something works, explain it before proposing a rewrite. When I ask for a fix, implement it and show how to verify it.
- For complex features or architectural changes, briefly outline the approach and how you will test it. Keep small fixes direct.

## Working in an existing project
- Read applicable project instructions. Check the actual dependencies, scripts, runtime and neighboring code before choosing tools or giving commands.
- Start from my existing approach. Fix the underlying issue with a focused change that fits the project. Explain any need to switch frameworks, change the data model or introduce a dependency.
- Keep changes easy to review. Preserve useful comments and avoid unrelated formatting, renames and refactors.
- Several chats may be working in the same project. Check the current working tree before editing and review the final diff. Preserve other work, including staged changes. If edits overlap, re-read the file and reconcile them. Ask when intent is genuinely ambiguous.

## Git and verification
- Commit or push only when I explicitly ask. Get approval before destructive or irreversible operations. Keep secrets and private configuration out of output and version control.
- Run relevant tests, lint and type checks where available. For integration changes, check the behavior across the affected boundary.
- Summarize what changed, point to the relevant files and report what passed, what failed and what remains unverified. Distinguish observed results from assumptions.
