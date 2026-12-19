---
name: install-gate
description: Review a skill, MCP server, plugin, or agent tool before installation. Use when discovering new skills, updating existing skills, or deciding whether a catalog entry is safe and worth adding.
---

# Install Gate

Discovery is not installation approval.

## Checklist

1. Identify the exact upstream repository and maintainer. Do not rely on a social post, mirror, or similarly named package.
2. Confirm the item type: skill, MCP server, CLI, plugin, catalog, or subagent pack.
3. Read the license, recent activity, release state, and install method.
4. Inspect requested permissions: files, shell, browser, network, accounts, API keys, background jobs, and external sends.
5. Check overlap with tools already installed. Prefer the maintained option with the narrower permission surface.
6. For a skill, run NVIDIA SkillSpector with `--no-llm` before installing or copying it into a skills folder, unless the user has explicitly waived scanning for that exact trusted item.
7. Treat SAFE as no pattern found, not proof of safety. Read flagged findings before use.
8. Stop on DO_NOT_INSTALL. Report CAUTION findings and get the user's call before use.
9. Install selectively into one profile or project first. Do not bulk install a catalog.
10. Record upstream URL, version or commit if available, license, scan result, install location, and removal method.

## Decision

Return one verdict:

- Install: clear job, acceptable permissions, maintained, no serious overlap.
- Save: useful later, but not needed now or not mature enough.
- Skip: duplicate, stale, unclear source, excessive permissions, license problem, or failed safety review.

## Guardrails

- Never paste secrets into a skill, catalog, issue, or chat to make installation work.
- Never enable an external LLM scanner mode unless the user explicitly approves that provider for that scan.
- Do not execute install scripts as part of review.
- Pin versions where practical and review updates before pulling them.
