# Agent Essentials

Lean universal setup template for every new agent. Checked 2026-12-18; skill lifecycle added 2026-12-23. Version 0.2.0.

This repo is the **core only**: routing, context control, install safety, permissions, model routing, memory, and verification. Domain tools live in the private companion repo `agent-specializations`. Nothing here auto-installs third-party code.

## Use it

1. Copy `templates/AGENTS.md` into the new agent/project and fill the blanks. Keep it short.
2. Add the three original on-demand skills in `skills/` (skill-router, context-budget, install-gate).
3. Review the dry-run plan, then install recommended external tools selectively:

```bash
python3 scripts/catalog.py validate
python3 scripts/catalog.py profiles
python3 scripts/catalog.py plan
python3 scripts/catalog.py plan --include-optional
```

4. Pick exactly one specialization from `agent-specializations`. Do not install every profile.

## Final core set

| Layer | Items | Activation |
| --- | --- | --- |
| Always-on | `templates/AGENTS.md` only | Short instructions every session |
| Mechanism | Native progressive disclosure | Skill descriptions route; bodies load on trigger |
| Original skills | skill-router, context-budget, install-gate | On demand |
| Recommended external | Vercel find-skills + Skills CLI, NVIDIA SkillSpector `--no-llm` | On demand / outside context |
| Optional | Anthropic skill-creator, Skill Loop, RTK, Context Mode, Basic Memory | Only when the job needs them |
| Watchlist | yya007 SkillFinder | Not installed; not Vercel |

Moved out of the old core: Superpowers, Anthropic document skills, Context7, and Playwright MCP. They are useful, but they are engineering/QA/documents tools, not universal essentials. See `docs/audit.md`.

## Rules that do not bend

- Discovery is not installation approval.
- Scan third-party skills with SkillSpector `--no-llm` before installing. Alex waived scanning only for Vercel find-skills itself, not for skills it finds.
- One primary skill at a time. Add a second only for a distinct step or verification role.
- Prefer read-only tools. Approval before external sends, posting, purchases, deploys, or destructive actions.
- No secrets in repos, skills, prompts, or chat. Use the harness credential store.
- Verify with a real check: test, build, screenshot, source, or reconciled numbers.

## Docs

- [Setup](docs/setup.md)
- [Audit: sufficiency, bloat, safety](docs/audit.md)
- [Skill lifecycle: gate, baseline, loop, prune](docs/skill-lifecycle.md)
- [Prebuilt stacks decision](docs/prebuilt-stacks.md)
- [Safety](docs/safety.md)
- [Evidence](docs/evidence.md)
- [Selection rubric](docs/selection-rubric.md)

Original material is MIT licensed. Third-party entries are link-first and keep their own licenses.
