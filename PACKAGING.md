# Installable skill distribution

The repository root remains the canonical source for URL-based use. For clients that accept skill folders or ZIP archives, stage the complete relevant repository contents inside a directory named `open-agent-collaboration` (matching SKILL.md frontmatter) and package that directory as `skill.zip`.

From the checked-out repository root on a machine with Python 3:

```sh
python scripts/package.py
```

The optional packaging script verifies local Markdown links, basic skill metadata and required files, then writes `dist/skill.zip`. It does not claim validation by every client or live interoperability. It does not require external packages. Users of compatible clients can install the archive through the client's skill installation interface, or extract it into the supported skill directory. Other users can simply provide the repository URL and request SKILL.md.

Do not install or execute unfamiliar repository scripts without inspecting them. Review the exact revision before sharing or importing a package.
