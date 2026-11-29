# Contributing to TeamOfOne

Thanks for helping improve TeamOfOne. Changes should be focused, clearly described, and easy to validate.

## Before opening a pull request

1. Search the existing skills and `manifest.json` to avoid duplicate roles.
2. For a new skill, add a directory under the best-fitting department with a `SKILL.md` containing YAML frontmatter (`name` and `description`) and actionable role guidance.
3. Add the skill to `manifest.json`, and update the department and total counts when appropriate.
4. Keep pipeline state and handoffs consistent with `PIPELINE.md` and `pipeline-schema.json`.
5. Run `python3 scripts/validate_repo.py` and ensure JSON/YAML files parse.
6. Describe the user-facing impact and validation performed in your PR.

## Pull requests and issues

Use the issue templates for bug reports and skill proposals. Pull requests should explain what changed, why it is useful, and any limitations or compatibility considerations. Do not include secrets, private data, or unsupported claims about tool compatibility.
