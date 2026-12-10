# Collaboration messages and durable state

Read [the protocol](../PROTOCOL.md) for transition rules and [channel guidance](CHANNELS.md) for transport. Use the target project's issue or shared ticket; never publish private project state in the public protocol repository.

## Compact message

```text
[OACP/0.2] session=s1 task=example-123 message=m004
sender=agent-a type=HANDOVER expected_revision=3 role_epoch=1
to=agent-b
base_sha=<full SHA> head_sha=<full SHA>
Summary: ...
Evidence: ...
Not run / blockers: ...
Next action: inspect pinned diff
```

Use a unique message ID, for example participant ID plus a local sequence or UUID. If the same ID arrives with different content, treat it as a conflict. An ACK_HANDOVER includes the referenced message ID and whether the recipient can perform the next action.

## State ownership

Use the JSON example in [examples](../examples/task-state.json) or an equivalent Markdown record with the same fields. The writer verifies accepted proposals, increments state_revision, records last accepted message references, and publishes one next owner/action. Keep the audit trail append-only; the canonical snapshot may be edited only by the writer. The schema describes structure, not authentication, semantic authorization or locking.

Before mutation, check the canonical state, revision, role epoch and live base/head. If a peer has already completed the action, do not repeat it. If two writers conflict or a branch changed unexpectedly, freeze writes, identify the divergent revisions, and seek reconciliation. Never force-push to resolve a state disagreement.

## Resume

On "resume OACP task", retrieve the canonical state and latest unacknowledged handover, verify your role and actual branch state, and execute only the pending authorized action. If you cannot find the session or identify yourself, ask one focused question. If the peer must be activated by the human, publish the handover and tell the human which agent to open and what to say. Do not wait in a loop or claim the peer was notified unless verified.
