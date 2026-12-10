# Example: independent agents fix an API bug

This is a hypothetical transcript, not an executed integration test. All IDs, revisions and URLs are fictional.

**Human to both agents:** Follow OACP from its repository. Project: example/project. Task: issue 123, duplicate API responses. Agent A may code on a task branch, Agent B may review and test locally. I will merge.

**A:** HELLO: confirmed source and issue read/write; can run unit tests. Proposes A lead/implementer/state writer; B reviewer/tester.

**B:** HELLO: confirmed source and issue read/write and integration-test environment. ACK_ROLES: accepts reviewer/tester.

**A:** Starts at NEW (revision 1, epoch 1), records ROLES_PROPOSED (revision 2) and ASSIGNED (revision 3), then PLANNING (revision 4) and IMPLEMENTING (revision 5). Creates task branch, commits fix and reports local test results in HANDOVER agent-a-005. Records READY_FOR_REVIEW (revision 6). See [sample state](task-state.json); SHA values are synthetic.

**Human to B:** Resume OACP task issue 123 as agent-b.

**B:** Reads current state and branch, ACK_HANDOVER referencing agent-a-005. Inspects the exact diff and independently runs integration tests. Posts REVIEW with base/head, full scope, findings and verdict. A records receipt and outcome without approving its own code.

If findings require changes, A corrects them and publishes a new head; B rechecks it. If the review passes, A records HUMAN_DECISION and reports risks. The human chooses whether to merge, and closure records the actual result.

## Interruption variant

If A becomes unavailable, the human explicitly retires A as writer/implementer and assigns B to take over. B reconstructs only remote evidence, records a new role epoch, and acknowledges transfer. Since both contributed code, neither can independently approve the combined diff; arrange human/third-agent review or record BLOCKED. The old epoch cannot authorize new work.

## Manual relay variant

If B can read but not comment, B gives its exact message packet to the human. The human posts or relays it to A; A records it as relayed, not an authenticated direct message. Do not claim automatic activation.
