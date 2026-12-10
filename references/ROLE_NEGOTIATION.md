# Role negotiation

## Startup handshake

On first activation, identify the human owner, project, task and channel; use a stable participant ID such as agent-a or agent-b, confirmed by the human or existing session record. Avoid names that imply a verified identity.

Each participant publishes HELLO: ID, actual repository read/write capability, issue read/write capability, execution and browser/staging capabilities, access limitations, task-relevant expertise, availability and independence. Mark unknowns explicitly. Never solicit credentials. The lead compares capabilities with task requirements.

If assignments are absent, ask the human once: "Who should lead coding and who should independently review? I recommend [assignment] because [confirmed capabilities]. Shall we use [shared channel]?" Include lead/coordinator, tester and state writer if separate. Use decisions already given in conversation; do not ask again.

Publish PROPOSE_ROLES in the shared channel, then affected participants ACK_ROLES or the human directly assigns roles. The writer records ASSIGNED with role epoch and next action. A participant can acknowledge only if it can perform the role. Silence is not acceptance. When both agents start simultaneously, neither assumes ownership merely by posting first; follow the human's assignment or designate one coordinator and reconcile proposals before coding.

## Roles and defaults

Lead/coordinator plans, decomposes and resolves integration; implementer owns code; reviewer independently verifies the exact diff; tester executes authorized checks; state writer maintains canonical state. Human owner sets scope and authorization. One participant may occupy multiple compatible roles; implementation and independent review of the same combined diff are incompatible.

For two agents, commonly A leads and implements while B reviews/tests, or A leads/reviews while B implements/tests. Choose by capability, not provider. If B cannot inspect source, it may test but is not an independent code reviewer.

## Changes and disagreements

Adaptive mode allows acknowledged role changes within existing human-delegated scope. Supervised mode requires explicit human approval of major assignments. Privilege expansion always requires direct authorization. Conflicting proposals or missing capabilities require a concise recommendation and human decision. See [role switching](ROLE_SWITCHING.md).
