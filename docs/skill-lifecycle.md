# Skill lifecycle

Checked 2026-12-23. Installing a skill is not the end of optimization. Every
installed skill moves through five stages, and a skill that cannot show its
numbers gets pruned.

## 1. Gate before install
- install-gate decision first: install, save, or skip.
- Scan third-party skills with SkillSpector `--no-llm` before installing.
  The only waiver is Vercel find-skills itself.
- Pin what was reviewed: source URL plus version or commit. An upstream
  update is a new install decision, not an automatic upgrade.

## 2. Baseline before tuning
Record one real run before changing anything: wall time, number of actions
(tool calls), token/cost estimate, and a quality check on the output.
Without a baseline, "faster" and "cheaper" are claims, not measurements.

## 3. Optimize in a loop, on a copy
- Trace the baseline run action by action and name the waste: redundant
  reads, oversized tool output, retries, steps the model could skip.
- Edit a copy of the skill, one waste source at a time. Never tune the
  live copy directly.
- Re-run the copy on a comparable input and blind-judge old vs new output:
  the judge does not know which version produced which output, and scores
  quality first, then time and cost.
- A human checks the outputs before promotion, especially on subjective
  work where a blind judge can reward worse output.
- Promote only when quality holds and time or cost actually drops. Keep
  the previous version so promotion can roll back.
- Tool for this stage: Skill Loop (optional manifest entry). Anthropic
  skill-creator covers authoring-time evals and trigger tuning; Promptfoo
  covers repeatable CI evals. Neither replaces the live-run loop.

## 4. Watch for drift and bloat
- Re-scan with SkillSpector `--no-llm` after any upstream update or local
  edit to a third-party skill.
- Watch trigger overlap: if two installed skills match the same requests,
  disable or remove the weaker duplicate. Routing cost is paid every
  session in skill descriptions.
- Log time, actions, and cost per skill run when the harness allows it.
  A skill whose cost creeps up gets another loop pass or gets cut.

## 5. Prune
- Review installed skills on a schedule: unused, duplicated, superseded,
  or failing its quality check means remove, not keep "just in case".
- Removal is recorded in DECISIONS.md with the reason, so the same skill
  is not re-added later without new evidence.
