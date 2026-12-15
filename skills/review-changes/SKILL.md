---
name: review-changes
description: Check Git staging, accidental files, clean-checkout readiness and commit contents when explicitly requested. Use mr-pre-review for general code reviews, MR or PR reviews and post-implementation review.
---

Establish the requested scope. For a pending commit, compare git status --short, git diff --cached and git diff. Report unstaged dependencies separately. For a branch review, confirm the intended base and inspect the diff from its merge base.

Trace changed behavior through callers and tests. Check whether a clean checkout would contain every required file. Look for accidentally staged build output, dependency directories, credentials, missing migrations and unexpected lockfile churn. Use the project's package manager and tracked conventions to judge lockfiles. Avoid displaying sensitive values.

Prioritize reproducible defects. For each finding, give a file and line, triggering condition, consequence and smallest useful correction. Distinguish pre-existing bugs from regressions. Preserve the author's approach where it works and explain the trade-off if a different algorithm is warranted.

Lead with findings in severity order. If there are none, say so and identify any meaningful testing gaps. A review alone leaves the index and working tree untouched.
