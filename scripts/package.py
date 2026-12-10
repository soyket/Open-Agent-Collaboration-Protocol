#!/usr/bin/env python3
"""Validate local source and build the portable OACP skill archive."""
import json
import posixpath
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "open-agent-collaboration"
TOP = {"SKILL.md", "README.md", "PROTOCOL.md", "PACKAGING.md", "CHANGELOG.md", "LICENSE"}
DIRS = {"agents", "assets", "references", "templates", "examples", "schemas", "evaluations", "scripts"}

def main():
    files = sorted(p for p in ROOT.rglob("*") if p.is_file() and not p.is_symlink()
                   and (p.relative_to(ROOT).as_posix() in TOP
                        or p.relative_to(ROOT).parts[0] in DIRS)
                   and "__pycache__" not in p.parts and p.suffix != ".pyc")
    paths = {p.relative_to(ROOT).as_posix() for p in files}
    required = TOP | {"agents/openai.yaml", "schemas/task-state.schema.json", "examples/task-state.json"}
    missing = required - paths
    if missing:
        raise SystemExit(f"Missing required files: {sorted(missing)}")
    head = (ROOT / "SKILL.md").read_text(encoding="utf-8").split("---", 2)
    if len(head) != 3 or head[0].strip() or not re.search(r"^name: " + NAME + r"$", head[1], re.M):
        raise SystemExit("Invalid skill name/frontmatter")
    if not re.search(r"^description: .{1,1024}$", head[1], re.M):
        raise SystemExit("Missing or invalid description")
    for path in files:
        if path.suffix == ".json":
            json.loads(path.read_text(encoding="utf-8"))
        if path.suffix != ".md":
            continue
        body = path.read_text(encoding="utf-8")
        for target in re.findall(r"!?\[[^\]]*\]\(([^ )#]+)(?:#[^)]*)?\)", body):
            if target.startswith(("https://", "http://", "mailto:")):
                continue
            resolved = posixpath.normpath(posixpath.join(path.relative_to(ROOT).parent.as_posix(), target))
            if resolved not in paths:
                raise SystemExit(f"Broken link: {path.relative_to(ROOT)} -> {target}")
    output = ROOT / "dist" / "skill.zip"
    output.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, f"{NAME}/{path.relative_to(ROOT).as_posix()}")
    print(f"Validated {len(files)} files; wrote {output}")

if __name__ == "__main__":
    main()
