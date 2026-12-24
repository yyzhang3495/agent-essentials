# Setup

Checked 2026-12-18. Setup is manual and selective. No script in this repo installs third-party code.

## 1. Template first
Copy `templates/AGENTS.md`, `templates/TASK.md`, and `templates/DECISIONS.md` into the agent/project. Fill role, scope, verification commands, permissions, and approval owner. Keep AGENTS.md lean; move detail into on-demand skills or docs.

## 2. Original skills
Copy or selectively install:
- `skills/skill-router`
- `skills/context-budget`
- `skills/install-gate`

These are original MIT material in this repo and were SkillSpector-scanned `--no-llm` before release. See `docs/audit.md` for the current scan results.

## 3. Recommended external tools
Review `python3 scripts/catalog.py plan` first.
- Vercel find-skills + Skills CLI for discovery/selective install. Audit waiver applies only to this Vercel item.
- NVIDIA SkillSpector for `--no-llm` scans before third-party skill installs.

## 4. Optional, only with a reason
- Anthropic skill-creator: when authoring or tuning skills. This is the Anthropic anti-bloat skill; on-demand, not always-on.
- Skill Loop: when a live skill is slow or expensive. Trace a run, edit a copy, blind-judge old vs new on quality, time, and cost. Gated download; scan before installing. See docs/skill-lifecycle.md.
- RTK: shell-heavy agents. Measure with its gain report; claims cover matched shell output only.
- Context Mode: long sessions with huge tool output. Trial instead of RTK first; do not stack token layers by default.
- Basic Memory: only if Markdown task/decision files stop being enough.

## 5. Specialize
Open `agent-specializations`, choose one profile, install its default set selectively, and add optional items only for a named gap. Re-run routing/context checks after adding a profile: if descriptions overlap, disable or remove the weaker duplicate.
