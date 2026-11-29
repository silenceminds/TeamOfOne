#!/usr/bin/env python3
"""Validate TeamOfOne's manifest entries and SKILL.md metadata."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "manifest.json"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"cannot read manifest.json: {error}")

    skills = manifest.get("skills")
    if not isinstance(skills, list):
        fail("manifest.json must contain a 'skills' array")

    expected_total = manifest.get("total_skills_including_orchestrator")
    expected_specialists = manifest.get("total_specialist_skills")
    if expected_total != len(skills):
        fail(f"manifest total says {expected_total}, but catalog has {len(skills)} entries")
    if expected_specialists != len(skills) - 1:
        fail(
            f"manifest specialist total says {expected_specialists}, "
            f"expected {len(skills) - 1}"
        )

    names: set[str] = set()
    paths: set[str] = set()
    problems: list[str] = []

    for index, skill in enumerate(skills):
        if not isinstance(skill, dict):
            problems.append(f"skills[{index}] is not an object")
            continue

        name = skill.get("name")
        relative_path = skill.get("path")

        if not isinstance(name, str) or not name.strip():
            problems.append(f"skills[{index}] has no non-empty name")
            continue

        if name in names:
            problems.append(f"duplicate skill name: {name}")
        names.add(name)

        if not isinstance(relative_path, str) or not relative_path.endswith("/SKILL.md"):
            problems.append(f"{name}: path must point to a SKILL.md file")
            continue

        if relative_path in paths:
            problems.append(f"duplicate skill path: {relative_path}")
        paths.add(relative_path)

        target = (ROOT / relative_path).resolve()
        if ROOT not in target.parents:
            problems.append(f"{name}: path escapes repository root")
            continue
        if not target.is_file():
            problems.append(f"{name}: missing file {relative_path}")
            continue

        content = target.read_text(encoding="utf-8")
        if not content.startswith("---\n"):
            problems.append(f"{relative_path}: missing YAML frontmatter")
            continue

        end = content.find("\n---", 4)
        if end == -1:
            problems.append(f"{relative_path}: unterminated YAML frontmatter")
            continue

        frontmatter = content[4:end]
        for field in ("name", "description"):
            if not re.search(rf"(?m)^{field}:\s*\S", frontmatter):
                problems.append(
                    f"{relative_path}: frontmatter requires non-empty '{field}'"
                )

        declared_name = re.search(
            r"""(?m)^name:\s*['"]?([^'"\s#]+)""",
            frontmatter,
        )
        if declared_name and declared_name.group(1) != name:
            problems.append(
                f"{relative_path}: frontmatter name {declared_name.group(1)!r} "
                f"does not match manifest {name!r}"
            )

    departments = manifest.get("departments", {})
    if not isinstance(departments, dict):
        problems.append("manifest 'departments' must be an object")
    else:
        department_total = sum(
            count for count in departments.values()
            if isinstance(count, int) and not isinstance(count, bool)
        )
        if department_total != len(skills):
            problems.append(
                f"department counts sum to {department_total}, expected {len(skills)}"
            )

    if problems:
        for problem in problems:
            print(f"ERROR: {problem}", file=sys.stderr)
        raise SystemExit(1)

    print(f"Validated {len(skills)} catalog entries and their SKILL.md metadata.")


if __name__ == "__main__":
    main()
