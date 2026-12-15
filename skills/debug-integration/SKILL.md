---
name: debug-integration
description: Trace a failing UI request, API response or background job across application layers, especially when a previously working client breaks after a change.
---

1. Identify one failing action and its expected result. Capture the first observable failure with credentials and personal data removed. Check the project's actual build tooling and environment conventions.
2. Trace the action from the caller to the receiving route or job. Compare the method, path, content type, field names, payload shape and expected response against the implementation on both sides. For a queued operation, distinguish enqueueing, execution and persistence.
3. Locate the first mismatch. For example, if an upload reaches the server but returns a validation error, compare the multipart field name with the handler parameter before changing networking settings. If the response succeeds but rendering fails, compare the returned object with the UI state assignment.
4. Preserve the established contract where possible. Make the smallest coherent fix in the responsible layer and cover it with a focused regression check.
5. Repeat the original action in an appropriate test environment. If a service is unavailable, exercise the boundary with a fixture and identify what still needs live verification.

Report the root cause, the affected paths and the evidence for the fix. Label an unconfirmed diagnosis as a hypothesis.
