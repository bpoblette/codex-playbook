---
name: mr-pre-review
description: Review GitLab MRs, GitHub PRs and local code changes after implementing a plan, before submission, or on "please review". Check reuse, placement, duplication and functional evidence. Handle authorized cleanup of numbered findings.
---

# MR pre-review

Default to a read-only review in chat. Do not edit files, stage changes, publish comments, approve a remote review or push on a review request.

## Establish coverage

1. Read applicable instructions and the requested scope. For a GitLab MR or GitHub PR, confirm the actual target and head, including forks. Inspect the full merge-base diff or the provider's complete patch. Check pagination and truncated files. For a local branch, verify the base before comparing. For work in progress, inspect staged, unstaged and relevant untracked files. Keep unrelated edits out of scope.
2. Compare the final change with its base, including earlier commits in the MR. Use current head line numbers. For a pending submission, include intended local changes separately. Identify any missing base, inaccessible files or incomplete coverage. Never claim an inaccessible diff is clean.
3. Inventory every added or modified method, constant and logical block across all hunks. Inspect surrounding code, callers, tests, lint configuration and comparable implementations. Track coverage internally. Review unchanged code for context only.

## Check each changed unit

- **Reuse and duplication.** Search by behavior as well as name for existing helpers, scopes, constants, validations and queries. Compare hunks across files for repeated extraction, branching and database reads. Check whether results can actually be shared across transactions, permissions and lifetimes. Prefer an existing equivalent or the smallest shared extraction.
- **Placement.** Trace the repository's real call path. For example, follow the local component, store and service boundaries. Keep controllers thin and put domain behavior on the owning model. Prefer existing abstractions. Introduce a service only when the work genuinely needs orchestration or cannot reasonably belong on the model. Reuse or extract shared regexes and domain names as named constants in the established location.
- **Mirrored rules.** When logic mirrors another repository, identify the source repository and symbol, compare inputs, edge cases and outputs, and check that the relationship is documented. Cite the source in the review. If unavailable, report the unverified dependency without inventing a mismatch. A short source reference is appropriate where it prevents future drift.
- **Improvement exception.** Check the rationale for a deliberate departure. Accept a demonstrated improvement such as an atomic update that prevents a race, a security fix, or fewer queries with equivalent results. Cite the relevant evidence briefly when useful. Do not demand conformity that reintroduces a defect.
- **Correctness and scope.** Trace behavior and regressions through callers. Flag actionable issues attributable to changed lines only. Skip linter-enforced style, unrelated refactors and personal preferences. Remove comments that paraphrase code. Keep rare, short comments that explain a non-obvious constraint or decision.
- **Coverage.** Check existing tests against the changed behavior. Suggest a spec only for a specific uncovered behavior and name that gap. Do not request a separate push for spec-only changes.

## Report once

Use one short table, ordered by impact. Combine duplicate findings. Anchor every suggestion to a changed line and cite a real precedent or concrete better alternative.

| # | File and line | Repository pattern or better alternative | Suggested change |
|---|---|---|---|

Use stable numbers for follow-up. If there are no actionable findings, omit the empty table and say so. Report incomplete coverage separately. For product or feature changes, verify that screenshots show the actual flow and outcome for the reviewed revision. Missing functional evidence blocks completion even when specs pass. State what remains unverified, without treating missing evidence as a code defect.

## Cleanup

When the user says "do the cleanup", apply the agreed findings in one cleanup commit. If they select findings, limit edits to those numbers. A request to fix selected items alone authorizes edits only. Recheck the current diff and finding locations first. Preserve unrelated work, including staged hunks. If the intended patch cannot be isolated safely, stop and explain the conflict.

Run relevant checks, repeat affected flows, refresh screenshot evidence and review the resulting diff before committing. Inspect the exact commit contents and verify the resulting commit. If nothing needs changing, skip the commit. Report the commit and any remaining limitations. Never push without an explicit request.
