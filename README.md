# Open Agent Collaboration Protocol (OACP)

**A lightweight, provider-independent protocol for independent AI agents and human engineers to plan, implement, test and review software together.**

OACP is a **portable instruction skill**, not a runtime, bot, or automation service. Agents can operate from separate conversations and tools, coordinated through a shared task record. GitHub Issues are the default communication channel; any mutually accessible system can be used.

## How it works

![Open Agent Collaboration Protocol v0.2 workflow](assets/oacp-overview-v0.2.svg)

Agents negotiate responsibilities according to their confirmed capabilities, coordinate through a shared task record, hand off changes using exact commit revisions, and independently review implementations before the human owner makes the merge decision.

## Why

Many multi-agent systems assume the same machine, terminal or model API. OACP is intended for agents that **do not share a runtime**. It makes handovers precise and review claims auditable, while keeping human oversight.

## Quick start

1. Give each agent the URL of this repository and the target project repository.
2. Ask each agent to read [SKILL.md](SKILL.md), plus relevant linked references.
3. Let agents report their confirmed capabilities and recommend who leads coding, tests and independently reviews. Confirm the assignments and designate one state writer.
4. Create or reuse a task issue in the **target project**, using [session template](templates/SESSION.md). Record the agreed roles, revision, permissions and next action.
5. Work through specification, implementation, evidence-based testing and review. Use isolated branches and exact commit SHAs.
6. Human owner reviews and merges by default.

### Copyable startup prompt

```text
Follow the Open Agent Collaboration Protocol:
https://github.com/soyket/Open-Agent-Collaboration-Protocol

Project: <project repository URL>
Task: <issue or task URL>

Read SKILL.md and the relevant references. Confirm your actual tools and
limitations, discover the existing task state, and propose suitable roles
with the other participant(s). Get acknowledgement or human confirmation
before implementation. Keep decisions and handovers in the project's
shared task channel. Do not merge without explicit human authorization.
```

### Resume or switch roles

Tell the next agent: `Resume OACP task <issue URL> as <participant ID>.` It reads the latest state and acts on its assigned pending action. For a role switch, tell the agents the new assignment; they record the new role epoch, transfer ownership and reassess review independence.

GitHub comments do not automatically wake a separate chat. Open the next agent yourself unless you have an authorized external orchestration system.

### Example role transition

Agent A starts as implementer, Agent B independently reviews. If A loses runtime access, A records an exact-SHA handover, the role owners agree to transfer implementation to B, and a different independent reviewer is arranged. The transition is logged and the new implementation is reviewed at its new SHA.

## Choose how to collaborate

- **Adaptive (default):** negotiate and adjust responsibilities within explicitly delegated scope.
- **Supervised:** the human confirms major assignments and transitions.
- Choose a minimal, standard, high-risk, review-only or parallel workflow independently of governance. Use GitHub, another shared ticket, or manual relay.

See [a complete hypothetical session](examples/two-agent-session.md), [protocol rules](PROTOCOL.md) and [channel adapters](references/CHANNELS.md).

## Design principles

- **Provider-independent:** no assumed hierarchy between AI models.
- **Adaptive:** negotiate and change roles based on real capabilities and blockers.
- **No shared runtime required:** shared written state suffices for handovers.
- **Evidence first:** distinguish observed tests from reported tests, and pin reviewed revisions.
- **Independent review:** authors cannot independently approve their own code.
- **Human-controlled:** protected-branch merges and sensitive operations require explicit authority.
- **Truthful interoperability:** no assumption that a GitHub comment automatically wakes another AI.
- **Minimal context:** the short skill entrypoint links to detailed references only when needed.

## Contents

| Path | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Main agent instructions |
| [PROTOCOL.md](PROTOCOL.md) | State, message and transition conventions |
| [references/CHANNELS.md](references/CHANNELS.md) | GitHub, shared tickets and manual relay |
| [schemas/task-state.schema.json](schemas/task-state.schema.json) | Machine-readable state structure |
| [examples/task-state.json](examples/task-state.json) | Synthetic task record |
| [evaluations/SCENARIOS.md](evaluations/SCENARIOS.md) | Repeatable acceptance scenarios |
| [PACKAGING.md](PACKAGING.md) | Optional installable skill archive |
| [CHANGELOG.md](CHANGELOG.md) | Version history |
| [references/ROLE_NEGOTIATION.md](references/ROLE_NEGOTIATION.md) | Capability-based role selection |
| [references/COLLABORATION_PROTOCOL.md](references/COLLABORATION_PROTOCOL.md) | Task state and communication |
| [references/DEVELOPMENT_WORKFLOW.md](references/DEVELOPMENT_WORKFLOW.md) | Branching, tests, review and parallel work |
| [references/ROLE_SWITCHING.md](references/ROLE_SWITCHING.md) | Reassignments, disputes and interruptions |
| [references/SECURITY_AND_PERMISSIONS.md](references/SECURITY_AND_PERMISSIONS.md) | Human permissions and trust boundaries |
| [templates/SESSION.md](templates/SESSION.md) | Session initiation |
| [templates/TECHNICAL_SPECIFICATION.md](templates/TECHNICAL_SPECIFICATION.md) | Implementation plan |
| [templates/IMPLEMENTATION_REPORT.md](templates/IMPLEMENTATION_REPORT.md) | Evidence-based coding handover |
| [templates/CODE_REVIEW.md](templates/CODE_REVIEW.md) | Independent review report |
| [templates/HANDOVER.md](templates/HANDOVER.md) | Role transfer and continuity |

## Compatibility

OACP is plain Markdown and can be read by most text-capable agents. `SKILL.md` follows a skill-style entrypoint convention, but not every AI client automatically installs skills from GitHub. For unsupported clients, explicitly provide the repository URL and ask the agent to read `SKILL.md`.

Automatic agent invocation, notifications, ticket updates and Git operations require real integrations and permissions. The protocol itself cannot provide them.

## Installable skill

The repository URL is sufficient for agents that can read Markdown. To build a correctly named skill folder and ZIP for clients that support skill installation, see [packaging](PACKAGING.md). No scripts are required for normal collaboration.

## Project status

**0.2.0 — reliability draft.** The protocol defines cooperative synchronization, not authenticated messaging or atomic locking. The evaluation scenarios are planned live trials, not proof of model adherence. Validate with independent agent sessions before claiming interoperability guarantees.

## Contributing

Suggestions, examples and protocol refinements are welcome through issues and pull requests. Do not include private project details or secrets in public submissions.

## License

[MIT](LICENSE).
