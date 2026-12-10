# Role negotiation

## Goal

Choose responsibilities according to verified capability, authorization, task fit, and independence. No fixed model hierarchy.

## Participants

An agent joining a session should state:

- Agent identifier and whether it can read/write the shared channel.
- Accessible repositories and branch/PR capabilities (confirmed, not guessed).
- Runtime, testing, staging and browser capabilities; limitations.
- Relevant subject-matter strengths and available context.
- Availability or usage constraints when known.
- Actions it cannot perform or is not authorized to perform.

Avoid soliciting secrets, token balances, or private credentials.

## Roles

- **Coordinator/lead:** understands requirements, decomposes work, tracks decisions and integration.
- **Implementer:** owns code changes on an agreed branch.
- **Reviewer:** independently examines the exact implementation diff and risks.
- **Tester:** runs checks in a known environment and reports evidence.
- **Human owner:** sets scope and authorization, resolves disputes, approves high-risk actions and merge by default.

Agents can have multiple roles on different tasks. The implementer may run tests and self-check, but cannot serve as the *independent* reviewer of its own changes.

## Selection procedure

1. Check for an existing role decision in the task record and any human assignment. Preserve it unless circumstances materially change.
2. Compare confirmed capabilities to the work: language/framework knowledge, repo access, ability to execute tests, environment access, availability and independence.
3. Propose a minimal role matrix, naming the decision-maker and owner of the next action.
4. Let the other participant acknowledge via the shared channel, or have the human confirm if agents cannot communicate. Silence is **not** consent.
5. If a suitable reviewer is unavailable, mark independent review `BLOCKED`; request human review or another reviewer. Never claim approval by default.
6. Persist the agreed matrix and evidence behind it before coding.

## Tie-breaking

Follow explicit human direction and security policy first. Otherwise favor the agent with demonstrated ability to complete the task and verify results. When neither can establish authority, ask the human once with a concrete recommendation; do not start competing implementations.

## Example

A task needs code modification and browser validation. Agent A can edit and run unit tests; Agent B can browse staging and inspect changes. Assign A implementation and unit testing, B functional testing and independent review, subject to B's demonstrated source access. If B cannot inspect the source diff, request a third reviewer.

For later reassignment, follow [ROLE_SWITCHING.md](ROLE_SWITCHING.md).
