---
name: context-budget
description: Reduce token and context waste by controlling tool output, delegating noisy work, summarizing evidence, and keeping stable instructions lean. Use for long tasks, large repositories, repeated tool output, or multi-agent work.
---

# Context Budget

Spend context on decisions and evidence, not raw noise.

## Rules

1. Define the question each tool call must answer before running it.
2. Prefer targeted search, line ranges, counts, and structured output over full dumps.
3. Keep full logs, large files, and raw web pages in files or local indexes. Bring back only relevant excerpts, paths, and conclusions.
4. Delegate noisy exploration to a subagent when available. Require a short evidence summary, not a transcript.
5. Keep project instructions short and stable. Put volatile task state in a task file, not in long-lived instruction files.
6. Load one primary skill at a time. Add supporting skills only for distinct steps.
7. Summarize completed phases with decisions, file paths, test results, and open risks. Do not repeat the whole history.
8. Preserve exact identifiers, numbers, URLs, and error messages that affect the next action.
9. Compact or start a fresh session at a phase boundary, after writing durable state to a file.
10. Measure before claiming savings. Report the baseline, method, and scope of any token reduction claim.

## Tool Output Pattern

For each large result, retain:

- Source and date checked
- Relevant finding
- Exact evidence needed later
- What was excluded and why
- Next action

## Guardrails

- Do not summarize away uncertainty, failed checks, or conflicting evidence.
- Do not use lossy summaries for legal, financial, medical, or security-critical exact text.
- Do not install a context plugin only because it advertises a large percentage saving. Verify what output it intercepts, where data is stored, and whether it can replay untrusted instructions.
