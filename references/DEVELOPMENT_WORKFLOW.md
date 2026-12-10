# Development, testing and review workflow

## Before changes

1. Read applicable project instructions and inspect current repository state.
2. Capture issue, base branch, base SHA, expected behavior and reproduction where possible.
3. Choose minimal, standard or high-risk workflow; use review-only for existing changes or parallel for multiple branches. Scale documentation accordingly.
4. Define acceptance criteria and files/components in scope; note uncertainty.
5. Establish branch ownership and reviewer independence.

For nontrivial tasks, start from [technical specification](../templates/TECHNICAL_SPECIFICATION.md). Minimal tasks still require scope, branch ownership, pinned revisions and applicable verification. High-risk tasks require explicit human risk decisions and stronger acceptance checks.

## Implementation

- Use an isolated task branch and small, comprehensible commits.
- Keep unrelated refactors and generated artifacts out of scope.
- Match security, accessibility, backward compatibility and data integrity requirements.
- Do not expose environment variables, tokens, customer data or private URLs.
- Describe deviations and request approval for material changes.
- The agent with source-control access pushes changes. Other agents may supply patches or instructions through the shared channel but cannot assume an automatic push.
- Before declaring completion, inspect the resulting diff and pin the exact implementation SHA.

## Verification evidence

Record environment, commands or manual steps, expected vs actual output, and status for each check:

- `PASS`: observed successful completion.
- `FAIL`: observed mismatch or error.
- `NOT RUN`: not attempted.
- `BLOCKED`: attempted but prerequisites unavailable.
- `NOT APPLICABLE`: justified omission.

Never turn an unperformed test into a pass based on another agent's assertion. Source review and runtime verification are different kinds of evidence.

## Independent review

Reviewer:

1. Reads plan and acceptance criteria.
2. Fetches the actual branch and pinned SHA; compares with the agreed base.
3. Inspects relevant surrounding code and possible regressions.
4. Reviews test evidence and independently tests when tools allow.
5. Distinguishes delta-only review from independent full-diff review; checks prior contributions and required acceptance checks.
6. Records actionable findings by severity: `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, `SUGGESTION`, with file references and verification conditions.
7. Concludes `CHANGES_REQUIRED`, `REVIEW_PASSED`, or `BLOCKED`.

A full REVIEW_PASSED verdict requires the current base/head, independent full-diff scope and satisfied required acceptance checks. A missing required check or lack of independence is BLOCKED, not an unconditional pass. Passing review is **not** equivalent to permission to merge.

## Corrections

Implementer responds to each finding with change/refutation and exact new SHA. Reviewer reassesses the new revision, including integration regressions. Do not reuse a pass from a superseded SHA.

## Parallel work

Create distinct branches and explicit file/API boundaries. Record shared contracts, dependency edges, integration owner and integration branch. Avoid concurrent writes to a single branch. Integrator evaluates the combined diff and reruns relevant tests; individual component passes do not prove integration correctness.

## Human handoff

State implementation SHA, reviewed SHA, status, untested scope, open findings, security/deployment risks and human decision required. The owner merges or authorizes another actor explicitly.
