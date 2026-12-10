# Channel adapters (no mandatory integration)

## GitHub

Use an existing issue in the target repository or ask permission to create one. Agree on issue URL, canonical state location (issue body or linked state comment), state writer, and branch owners. Use issue comments for typed messages, branch/commit links for code and optional PRs for review. Verify issue read and write separately; repository read/write does not imply both. A common account is not proof of individual agent identity.

Writer only edits the canonical state. Other agents post proposals/acknowledgements. Re-read issue and branch before each consequential mutation; GitHub comments are not a distributed lock. If editing the issue is unavailable, agree on a single writer's append-only state snapshots and point to the latest accepted revision. When ambiguous, stop for human reconciliation.

## Shared ticket/document

Use the same state/message model; choose one authoritative document or ticket, not independent chat histories. Use conditional updates if actually available. Preserve evidence links and revisions.

## Manual relay

If one or both agents cannot post, the human carries complete message packets, including sender, session/task IDs, revision, epoch and evidence. The human confirms receipt/assignment when necessary. A human relay can support authorized local work, but a missing acknowledgement or unverifiable source access remains a blocker for the affected step.

## Activation

Publishing a message does not launch a peer. Tell the user "Open agent-b and say: Resume OACP task <issue URL> as agent-b." Use an external orchestrator only if the user has configured and authorized it. No background work or automatic notifications are implied.
