# Essentials audit

Checked 2026-12-18. Three independent checks were run: sufficiency, overlap/bloat, and safety/install risk. Every item from the old 12-item core was challenged.

## Check 1: Sufficiency
A new agent needs: role/scope, routing, context control, install safety, permissions, model routing, memory/state, verification, and a discovery path. The template plus three original skills cover the behavior. Vercel find-skills covers discovery. SkillSpector covers the scan gate. No domain tool is required for every agent.

Gaps closed by guidance instead of tools: permissions, model routing, loop cap, memory files, verification, cost visibility. Adding MCP servers for these would cost context every session.

## Check 2: Overlap and bloat
Old core had 12 items. Final required/recommended set is 6 manifest entries plus the AGENTS template.

| Old core item | Decision | Why |
| --- | --- | --- |
| Native progressive disclosure | Keep, mechanism | Zero-install routing; descriptions only until trigger |
| skill-router | Keep, on-demand | Chooses smallest set when skills overlap |
| context-budget | Keep, on-demand | Controls tool output/delegation/summaries |
| install-gate | Keep, on-demand | Install/save/skip decision and permission review |
| Vercel find-skills | Keep, recommended | Trusted discovery/selective install; catalog stays external |
| NVIDIA SkillSpector | Keep, recommended external | Scan gate outside model context |
| Anthropic skill-creator | Demote to optional | Anti-bloat at authoring time, but heavy and rarely triggered |
| Superpowers | Move to engineering/QA | Software methodology, not universal; bootstrap would fight skill-router |
| Anthropic document skills | Move to documents-research | File-format specialization; per-folder licenses |
| Context7 | Move to engineering | Library-docs tool for coding agents |
| Playwright MCP | Move to QA default, optional elsewhere | Large MCP surface; enable per project |
| RTK | Demote to optional | Shell-heavy only; hook sees command strings; measure first |

Context burden: always-on cost is the short AGENTS template plus skill descriptions. The three original skill descriptions are about 190-225 characters each; bodies load only on trigger. External tools add no model context until enabled. MCP servers are excluded from essentials because their tool descriptions tax every session.

## Check 3: Safety and install risk
- Link-first: no third-party skill code is vendored.
- SkillSpector `--no-llm` is required before third-party skill installs. The only waiver is Vercel find-skills itself.
- yya007 SkillFinder is not Vercel and stays watchlist.
- Bulk catalogs/persona packs are rejected as installs; see `docs/prebuilt-stacks.md`.
- Prior DO_NOT_INSTALL items stay out. CAUTION items stay optional with review notes in specializations.
- No secrets, private messages, or raw exports are included.
- Original skills scanned 2026-12-18 with SkillSpector 2.12.0 `--no-llm`: skill-router SAFE score 0, context-budget SAFE score 0, install-gate SAFE score 0, zero issues each. Re-run after edits.

## Recheck 2026-12-23: the missing lifecycle
A recheck against a live skill-optimization workflow found a real gap: the
repo gated installs and benchmarked authoring, but had no stage for
optimizing a skill already in use, no baseline measurement rule, no
blind-judge promotion gate, no drift re-scan rule, and no prune schedule.
Cost visibility was claimed as guidance but the AGENTS template never asked
for time, action, or cost records. Fixed by adding Skill Loop as an
optional entry, docs/skill-lifecycle.md, and measurement lines in the
AGENTS template. Essentials stays lean: the loop is on-demand, not
always-on, and no new MCP surface was added.

## Verdict
Essentials is sufficient as a starting template and debloated: one always-on file, three on-demand original skills, two recommended external tools, five optional upgrades, one watchlist item. Anything else must earn its place through a specialization profile.
