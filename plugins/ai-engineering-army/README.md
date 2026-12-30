# AI Engineering Army

AI Engineering Army: portable engineering workflows, controlled delegation, read-only reviews, evidence-based verification, and bounded repair.

This folder is the Claude Code plugin as submitted to the Anthropic plugin directory. It holds only the manifest, the listing icon, the skills, and the license.

Do not edit it by hand. It is generated from the canonical skills in `.agents/skills/` with `python tools/aiea.py directory-plugin`, and `python tools/aiea.py validate` fails when it drifts from them.

## Skills

- `/ai-engineering-army:aiea-bootstrap`
- `/ai-engineering-army:architecture-design`
- `/ai-engineering-army:architecture-review`
- `/ai-engineering-army:backend-review`
- `/ai-engineering-army:bounded-repair`
- `/ai-engineering-army:browser-qa-review`
- `/ai-engineering-army:controlled-delegation`
- `/ai-engineering-army:data-review`
- `/ai-engineering-army:evidence-verification`
- `/ai-engineering-army:frontend-review`
- `/ai-engineering-army:implementation-workflow`
- `/ai-engineering-army:integration-handoff`
- `/ai-engineering-army:repository-reconnaissance`
- `/ai-engineering-army:requirements-discovery`
- `/ai-engineering-army:security-review`
- `/ai-engineering-army:task-planning`
- `/ai-engineering-army:testing-review`

## Install

In Claude Code 2.1.275 or later:

```text
/plugin install ai-engineering-army --marketplace himanshu231204/ai-engineering-army
```

Start with `/ai-engineering-army:aiea-bootstrap` and give it your task.

Developer guide: https://github.com/himanshu231204/ai-engineering-army/blob/main/docs/getting-started.md
