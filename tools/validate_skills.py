#!/usr/bin/env python3
"""Validate the ai-video-skills library.

Checks every skills/<name>/SKILL.md for the invariants the README promises:
  * the file exists and is non-trivial (> 200 bytes of real content)
  * it opens with a title heading or YAML frontmatter
  * it is indexed in the README skills table
  * it contains no private/local material that must never be published:
    absolute home paths, TODO/FIXME placeholders, or lorem ipsum

Usage:
    python3 tools/validate_skills.py [--root PATH] [--quiet]

Exit code 0 = library is clean, 1 = problems found (printed one per line).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

MIN_BYTES = 200
FORBIDDEN = [
    (re.compile(r"/home/[A-Za-z0-9_.-]+/"), "absolute home path"),
    (re.compile(r"\bTODO\b|\bFIXME\b"), "unfinished placeholder"),
    (re.compile(r"lorem ipsum", re.I), "lorem ipsum filler"),
]


def skill_dirs(root: Path) -> list[Path]:
    skills = root / "skills"
    if not skills.is_dir():
        return []
    return sorted(p for p in skills.iterdir() if p.is_dir())


def check_skill(root: Path, skill_dir: Path, readme_text: str) -> list[str]:
    problems: list[str] = []
    name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{name}: missing SKILL.md"]
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    if len(text.encode("utf-8")) < MIN_BYTES:
        problems.append(f"{name}: SKILL.md too small ({len(text.encode('utf-8'))} bytes < {MIN_BYTES})")
    stripped = text.lstrip()
    if not (stripped.startswith("#") or stripped.startswith("---")):
        problems.append(f"{name}: SKILL.md must open with a heading or frontmatter")
    if f"skills/{name}/SKILL.md" not in readme_text:
        problems.append(f"{name}: not indexed in README.md skills table")
    for pattern, label in FORBIDDEN:
        if pattern.search(text):
            problems.append(f"{name}: contains {label}")
    return problems


def validate(root: Path) -> list[str]:
    readme = root / "README.md"
    if not readme.is_file():
        return ["README.md missing at repo root"]
    readme_text = readme.read_text(encoding="utf-8", errors="replace")
    problems: list[str] = []
    dirs = skill_dirs(root)
    if not dirs:
        problems.append("no skill directories found under skills/")
    for d in dirs:
        problems.extend(check_skill(root, d, readme_text))
    # Reverse check: README must not index skills that do not exist.
    for m in re.finditer(r"skills/([A-Za-z0-9_.-]+)/SKILL\.md", readme_text):
        if not (root / "skills" / m.group(1) / "SKILL.md").is_file():
            problems.append(f"README indexes missing skill: {m.group(1)}")
    return problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--quiet", action="store_true", help="only print the summary line")
    args = ap.parse_args(argv)
    problems = validate(args.root)
    count = len(skill_dirs(args.root))
    if problems:
        if not args.quiet:
            for p in problems:
                print(f"FAIL {p}")
        print(f"{count} skills checked, {len(problems)} problem(s)")
        return 1
    print(f"{count} skills checked, 0 problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())
