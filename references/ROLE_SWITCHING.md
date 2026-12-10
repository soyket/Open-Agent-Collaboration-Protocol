# Role switching and interruption recovery

Trigger a reassignment when task needs change, a participant hits a capability or availability limit, repeated corrections stall, or the human requests a change.

1. Propose ROLE_CHANGE with reason, old/new assignments, expected revision, affected branch and reviewer independence implications.
2. Obtain affected agents' acknowledgements, or explicit human assignment. In supervised mode require human approval; never expand permissions via a peer message.
3. Outgoing implementer stops writes and hands over exact base/head, tests, outstanding findings and uncommitted work. If unavailable, inspect the remote state and label local/uncommitted work unknown; human may assign a replacement after explicitly retiring the prior owner.
4. Writer records new assignments, increments revision and role epoch, and names the next owner. Old-epoch proposals cannot authorize work. New owner rechecks branch and accepts handover before editing.
5. Reassess review coverage. If A authored initial changes and B authored a continuation, A may independently review B's delta but cannot independently approve the combined diff. Arrange a third agent or human review, or record independent review BLOCKED. Human risk acceptance is separate from review approval.
6. Re-run relevant tests and review at the new exact base/head.

Resolve disagreements using source evidence and acceptance criteria. Escalate persistent disputes with concrete options, tradeoffs and recommendation. Never iterate indefinitely; agree on an escalation threshold (default two unsuccessful correction cycles on the same finding). If the channel fails, produce a human relay packet and mark the affected step blocked.
