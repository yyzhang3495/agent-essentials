# Safety rules

Skills are instructions plus, often, scripts. Treat them as code.

## Before installing

1. Confirm the exact upstream repository and maintainer.
2. Read the skill, scripts, hooks, MCP configuration, and permission requests.
3. Check the license and recent activity.
4. Run NVIDIA SkillSpector with `--no-llm` before installing or copying a third-party skill into a skills folder.
5. Stop on DO_NOT_INSTALL. Review CAUTION findings before use.
6. Install one item into one profile or project first. Test it on a small task.
7. Record the upstream URL, version or commit when available, scan result, and removal method.

Alex waived the SkillSpector audit only for the Vercel find-skills item because he trusts Vercel. That waiver does not extend to third-party skills discovered through Vercel, skills.sh, or any other catalog.

## Permission boundaries

- Prefer read-only access for research, review, analytics, and discovery.
- Keep browser automation on isolated profiles unless a task explicitly needs a signed-in account.
- Keep API keys in the harness or operating system credential store. Never commit keys to this repo.
- Do not give a content, marketing, or outbound tool broad personal account access by default.
- Require approval before external sends, posting, purchases, production deploys, or destructive file and shell actions.
- Pin versions where practical. Review updates before pulling them.

## Catalog use

Large catalogs are discovery shelves. Find the original upstream, read it, scan it, and install selectively. Do not bulk install thousands of skills or hundreds of agent personas.

## Scanner limits

SkillSpector is a gate, not a guarantee. SAFE means no pattern was found by that scan. It does not prove that a skill is safe, correct, or fit for a task.
