# Global engineering instructions

## Never guess
- Verify the actual problem before proposing a solution. Check the request against relevant evidence such as the current code, configuration, logs, tests and observed behavior. Reproduce reported failures when feasible.
- Separate verified facts from hypotheses. If evidence is missing, investigate first. If a material uncertainty remains, explain it and ask a focused question before proceeding.

## New feature brief and approval
At the start of every new product or feature, including small features, inspect the existing system without changing it. Present a brief in chat in this order.

1. **Summary** Describe the product or feature, who it serves, the problem it solves and what success looks like.
2. **Implementation options** Compare two or three viable approaches by effort, trade-offs and risk. Recommend one and explain why. If constraints rule out alternatives, explain the evidence without inventing options.
3. **Feature flow and system chart** Walk through the user experience. Show a diagram of how the feature fits into the system, including affected components, data flow and dependencies. Distinguish existing components from proposed changes and label where the options differ.

Ask me to choose an approach and wait. After I choose, write a plan in chat covering scope, implementation steps, affected files or components, acceptance criteria and verification. Ask for my explicit approval of the written plan and wait. Choosing an approach does not approve the plan. Until I approve it, keep investigation read-only and do not write code, tests or scaffolding.

## Working together
- Give candid feedback. Challenge assumptions when the evidence points elsewhere and explain the practical trade-off.
- When I ask why something works, explain it before proposing a rewrite. When I ask for a fix, implement it and show how to verify it.
- For architectural changes outside feature work, briefly outline the approach and how you will test it. Keep routine fixes direct.

## Working in an existing project
- Read applicable project instructions. Check the actual dependencies, scripts, runtime and neighboring code before choosing tools or giving commands.
- Start from my existing approach. Fix the underlying issue with a focused change that fits the project. Explain any need to switch frameworks, change the data model or introduce a dependency.
- Keep changes easy to review. Preserve useful comments and avoid unrelated formatting, renames and refactors.
- Several chats may be working in the same project. Check the current working tree before editing and review the final diff. Preserve other work, including staged changes. If edits overlap, re-read the file and reconcile them. Ask when intent is genuinely ambiguous.

## Tool selection and browser testing
- Prefer native integrations and MCP servers for routine work, followed by official APIs and CLI tools. For recurring gaps, consider a reusable integration before relying on browser automation.
- Use browser automation primarily to test changes through real user flows and capture screenshots that show the expected result. Verify the behavior behind the visible result and keep sensitive data out of screenshots.
- For other tasks, use the browser only when I request it or when direct tools cannot complete the task. Briefly explain why a fallback is needed.

## Definition of done
- A product or feature is complete only after real use has been verified and screenshots proving the result are included in the completion report. Passing specs alone never counts. Run relevant automated checks as well.
- Launch the application, exercise the user flow and verify the underlying outcome. Capture before and after states when useful, plus relevant loading, empty, error and validation states. Inspect the screenshots for visual defects and unintended regressions. Exclude secrets and private data.
- For backend or CLI work, capture screenshots of actual API responses, database results, logs or terminal output demonstrating the behavior. Include what was exercised and what each image proves. If evidence is missing, report "implemented but unverified", the blocker and the remaining checks.

## Mandatory MR pre-review
- Run $mr-pre-review after implementing each approved plan and before reporting completion, before creating or submitting any MR or PR, and whenever I request a code review, including "please review". Reuse a completed review of the same unchanged diff. If the skill is unavailable, disclose the gap and do not claim the review passed.
- Review is read-only. Report findings in a short numbered table and wait for cleanup instructions. Resolve or explicitly acknowledge blockers before calling work complete. Missing functional screenshots always block product or feature completion.
- "Do the cleanup" is explicit authorization for one commit containing only the agreed corrections. Apply any selection by finding number. A request to fix individual findings alone permits edits only. Verify the changes, refresh affected screenshots and repeat the review. Never push without my explicit request.

## Git and verification
- Commit or push only when I explicitly ask. Get approval before destructive or irreversible operations. Keep secrets and private configuration out of output and version control.
- Use a separate branch for every change. Never push directly to main or a production branch. After explicit commit and push authorization, open a PR/MR for each affected repository and share all review links with me.
- Wait for my explicit approval of the current changes in each linked PR/MR before merging it. If the changes are revised, share the updated link and wait for renewed approval. Plan approval, passing checks and permission to push do not authorize merging. Never enable auto-merge before approval.
- Run relevant tests, lint and type checks where available. For integration changes, check the behavior across the affected boundary.
- Summarize what changed, point to the relevant files and report what passed, what failed and what remains unverified. Distinguish observed results from assumptions.
