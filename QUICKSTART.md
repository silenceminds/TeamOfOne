# TeamOfOne quick start

Get started with a skill in a few minutes. The repository contains standalone `SKILL.md` folders; install only the roles you need, or use the Claude Code marketplace plugin.

## Install with Claude Code

In Claude Code, add the marketplace and install the focused core set:

```text
/plugin marketplace add silenceminds/TeamOfOne
/plugin install teamofone-core@teamofone
```

To install the complete collection instead, use `/plugin install teamofone@teamofone`.

## Install skills manually

Clone the repository, then copy individual skill folders into the skills directory used by your agent:

```bash
git clone https://github.com/silenceminds/TeamOfOne.git
mkdir -p .claude/skills
cp -R TeamOfOne/00-orchestrator/teamofone-orchestrator .claude/skills/
cp -R TeamOfOne/02-engineering-architecture/cto .claude/skills/
```

For other supported tools, use their skills directory instead:

| Tool | Skills directory |
| --- | --- |
| Claude Code | `.claude/skills/` |
| OpenAI Codex | `.agents/skills/` |
| GitHub Copilot | `.github/skills/` |
| Google Antigravity | `.agent/skills/` |

Copy any skill folder containing a `SKILL.md`; you do not need to copy the entire collection. For a global install, use the tool's documented user-level skills directory.

## Explore the repository

| Path | Contents |
| --- | --- |
| `00-orchestrator/` | Master orchestrator for coordinating multi-role work |
| `01-executive-strategy/` – `10-people-contractors/` | Specialist skills grouped by business function |
| `11-scheduled-web-research/` | Daily research roles |
| `12-social-community-monitoring/` | Social and developer-platform monitoring roles |
| `13-pdf-leads-delivery/` | PDF reports and delivery helpers |
| `14-essential-watchdogs/` | Monitoring, risk, and quality checks |
| `manifest.json` | Skill catalog and department counts |
| `PIPELINE.md`, `pipeline-schema.json` | Pipeline handoff protocol and state schema |
| `marketplace.json`, `plugin.json` | Claude Code marketplace/plugin metadata |

Browse `manifest.json` to find a skill by name and path. Each skill lives in its own directory and documents its role and usage in `SKILL.md`.

## Try a skill

Once installed, invoke a skill by asking your agent to use it for a concrete task. For example: “Use the CTO skill to review this service's architecture and list the top three risks.” For coordinated work, ask for the TeamOfOne orchestrator and provide a goal, constraints, and desired deliverables.

## Validate changes locally

The validation script uses Python 3's standard library. Run it from the repository root:

```bash
python3 scripts/validate_repo.py
```

GitHub Actions also checks JSON metadata and YAML syntax on pull requests.
