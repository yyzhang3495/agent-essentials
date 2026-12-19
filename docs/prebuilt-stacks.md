# Prebuilt stack decision

Checked 2026-12-18. Question: adopt a pre-established stack instead of building ours?

## Verdict
Build ours. Use prebuilt stacks as a parts bin only. None is simultaneously lean by default, universal across Alex's businesses, OpenCode/H66-friendly, and safe to bulk install.

| Candidate | Strength | Why it lost as the base |
| --- | --- | --- |
| ECC | Huge maintained catalog, hooks, memory, security scanning, multi-harness adapters | Hundreds of skills/agents/commands; description truncation and overlap are the problem we are solving. Cherry-pick singles after scan. |
| Oh My OpenCode / Oh My OpenAgent | Strong OpenCode orchestration, background agents, curated MCPs | Heavy always-on harness layer, many hooks/agents, source-available license, compatibility churn. Test in a throwaway project only if OpenCode native subagents prove insufficient. |
| wshobson/agents | Cross-harness generated catalog, validation/evals, selective singles | Catalog, not a lean template. 199 agents/186 skills/103 commands per upstream README. Optional singles in engineering/QA. |
| oh-my-agent | Workflows, presets, test gates, portable .agents source | Engineering-team shaped, hook/workflow surface, still more system than a universal core. Borrow gate ideas, not the whole stack. |
| agency-agents | Broad specialist personas | Persona bloat, broad permissions in copied agents, weak verification. Alex's agents are separate lanes, not a startup roster. |
| VoltAgent subagents | Category subagent packs | Bulk category installs, variable quality/permissions. Single-agent borrowing only with tool trimming. |
| Agentic Awesome Skills | Massive discovery shelf | Imported skills with mixed provenance/licenses. Discovery only; find upstream, scan, install selectively. |
| Superpowers | Best process methodology | Adopted selectively in engineering/QA, not as universal core; bootstrap forcing skill checks would add always-on friction. |

## Anthropic anti-bloat skill
The Anthropic item is `skill-creator`: progressive disclosure, concise skill bodies, with/without evals, token/time benchmarks, and trigger-description tuning. It prevents bloat when authoring skills. It does not route runtime skill selection, so it complements skill-router/context-budget rather than replacing them. Placement: optional on-demand in essentials, referenced by QA. Not always-on. Claude Code /skill-doctor is the separate installed-skill pruning command; it is not an Anthropic skills-repo skill. No local installed copy was found under `~/workspace/custom-skills` during the check; repo inclusion is link-first.
