# AI Engineering Army (AIEA)

AIEA is an open-source, portable Agent Skills framework for Claude Code, Codex, and OpenCode. It improves engineering workflows in the coding host people already use. It is not a standalone coding agent, orchestration engine, or application.

**Source version:** `1.5.0` (unreleased until the `v1.5.0` tag is published; see CHANGELOG.md) · **License:** MIT

**Documentation:** [developer guide](docs/getting-started.md) · **Support:** [GitHub issues](https://github.com/himanshu231204/ai-engineering-army/issues) · **Security:** [security policy](SECURITY.md)

Start with the [developer guide](docs/getting-started.md) for installation,
your first task, and troubleshooting. Use explicit bootstrap activation when
you want to select the workflow directly. Structural packaging and historical
host exercises do not establish automatic activation or current native host
behavior; see [the evidence and limits](docs/verification-status.md).

**What this plugin reads, writes, and sends.** The plugin declares seventeen
skills and nothing else: no hooks, no MCP servers, no commands, no agents, no
connectors. It reads only its own bundled skill files, stores nothing, sends
nothing, and makes no network requests or telemetry. The single file that
executes is the optional OpenCode 2 registration module, which imports only
`node:fs/promises` and `node:url` to read its bundled index and skill files and
register skill definitions.

Skills are instructions the host's agent follows under the permissions you
already granted it. They read the project files you point the agent at, using
your own tools and your own credentials. Several skills explicitly forbid
publishing, deploying, pushing, or sending anything without your authorization.

There is no AIEA service. Nothing is received, so nothing is retained.
`AGENTS.md` at the repository root is a contributor instruction file for people
working *in* this repository; it is not loaded as plugin context. The plugin
ships its own user-facing context in the `aiea-bootstrap` skill. This plugin is
a professional developer tool and is not intended for users under 18.

## What v1 includes

- A Claude Code marketplace/plugin adapter and standalone plugin ZIP.
- A Codex plugin/local-marketplace ZIP and an optional OpenCode 2 skill-registration plugin.
- Seventeen portable skills: ten core workflow skills and seven read-only specialist contracts.
- A dependency-free Python CLI to validate and list skills and build ZIP packages for supported hosts.
- Host compatibility guidance for native discovery and packaged skill locations.
- Security, contribution, release, evaluation, and final architecture documentation.
- A small evaluation fixture for the separate ArmyBench project.

## Claude Code plugin

AIEA includes a Claude Code plugin and its own marketplace. The following commands
install the version currently available on the repository default branch:

```text
/plugin marketplace add himanshu231204/ai-engineering-army
/plugin install ai-engineering-army@aiea-marketplace
```

Start with `/ai-engineering-army:aiea-bootstrap`. To try a local checkout, use
`claude --plugin-dir /path/to/ai-engineering-army` from a separate target project.
See [plugin installation, all skill commands, and smoke checks](docs/claude-code-plugin.md).
No Python is needed to use the installed plugin; Python is for maintainer tooling.

## Codex and OpenCode plugins

Build the matching adapter from this checkout:

```sh
python tools/aiea.py package --host codex-plugin
python tools/aiea.py package --host opencode-plugin
```

Extract each ZIP into its own directory. For Codex, add the extracted local
marketplace and install `ai-engineering-army@aiea-marketplace`. For OpenCode 2, add the extracted
directory to your project's `plugins` configuration. Follow the exact commands
in the [Codex adapter](adapters/codex/README.md) or
[OpenCode adapter](adapters/opencode/README.md). Keep either plugin or project
skills enabled per host/project to avoid duplicates. Native installation and
model-driven use of these new adapters remain unverified.

## Quick start

Requires Python 3.10 or later. The CLI uses only the Python standard library.

```sh
python tools/aiea.py --version
python tools/aiea.py validate
python tools/aiea.py list
python tools/aiea.py list --group core
python tools/aiea.py version --check
```

Build a package for a target project:

```sh
python tools/aiea.py package --host claude-code
python tools/aiea.py package --host codex
python tools/aiea.py package --host opencode
```

Archives are written to `dist/` and contain the host's skill path. Extract the archive at the target project's root after reviewing the package and checking for existing skill-name conflicts. To select only specific skills, repeat `--skill`:

```sh
python tools/aiea.py package --host claude-code --skill aiea-bootstrap --skill security-review
```

Codex and OpenCode can also discover the canonical `.agents/skills/` directory directly when the repository itself is the target project. Claude Code project skills use `.claude/skills/`; the CLI produces that layout for Claude Code.

See [CLI usage](docs/cli.md), [host compatibility](docs/host-compatibility.md), and the [v1 definition of done](docs/version-1.md).

Published packages are available from the
[GitHub releases page](https://github.com/himanshu231204/ai-engineering-army/releases)
with `SHA256SUMS`. Local unreleased source changes are not published artifacts.

Maintainers can prepare all six packages, release notes, and checksums locally:

```sh
python tools/aiea.py release
```

The bundle is written to `dist/release-<VERSION>/`. This command does not publish.
See [the release procedure](docs/release.md).

See [verification status](docs/verification-status.md) for observed host checks and
[manual workflow validation](docs/workflow-validation.md) for the repair/delegation checklist.

## Workflows and specialist agents

The [skill catalog](docs/skill-catalog.md) maps the engineering lifecycle: inspect,
clarify, design as needed, plan substantial work, delegate bounded reviews,
implement through one writer, verify/repair, and hand off. Load only relevant skills.

Specialist contracts cover architecture, backend, data, frontend, security,
testing, and browser QA. The [delegation contract](docs/specialist-contracts.md)
defines inputs, permissions, evidence, and escalation. Hosts provide independent
agent processes; without them, the lead applies contracts directly and reports
that limitation. Browser QA distinguishes source analysis from live observations.

## Project principles

- **Portable skills first:** canonical sources live in `.agents/skills/` and use the [Agent Skills format](https://agentskills.io/specification).
- **Hybrid activation:** use a host's native discovery where available; bootstrap guidance helps when activation is manual or inconsistent.
- **Controlled delegation:** independent read-only specialists may analyze in parallel; one lead integrates changes as the sole active writer.
- **Evidence-based completion:** keep a run ledger in session by default, reserve repairs before changes (two per failure and five per run by default), and report one scoped outcome with evidence and limits.
- **Least privilege:** skills provide instructions; they do not grant tools, credentials, or permissions.
- **Optional runtime later:** managed coordination may be considered separately without making skills depend on it.

## Repository map

- `.agents/skills/` — canonical core skills and specialist contracts.
- `skill-registry.json` - portable skill names and core/specialist groups.
- `.version-bump.json` - every file that carries the repository version.
- `.github/` - validation and release workflows, issue templates, and the pull request template.
- `.claude-plugin/` — Claude Code plugin manifest, marketplace catalog, and listing icon.
- `.codex-plugin/` - Codex plugin source manifest.
- `tools/aiea.py` — validation, listing, and host package CLI.
- `adapters/` — host discovery and packaging guidance; see verification status for observed checks.
- `evaluations/fixtures/` — small, host-neutral examples.
- `docs/` — vision, final architecture, v1 acceptance, security, contribution, CLI, host, and release guidance.
- `AGENTS.md` — shared coding-agent instructions.

ArmyBench is a separate project. This repository does not contain its application, runner, scoring service, or benchmark dataset. The initial evaluation stack is Next.js, FastAPI, and PostgreSQL.

## Development checks

```sh
python tools/aiea.py validate
python -m unittest discover -s tests -v
python tools/aiea.py package --host claude-code-plugin --output .tmp/packages
python tools/aiea.py package --host claude-code --output .tmp/packages
python tools/aiea.py package --host codex --output .tmp/packages
python tools/aiea.py package --host opencode --output .tmp/packages
python tools/aiea.py package --host codex-plugin --output .tmp/packages
python tools/aiea.py package --host opencode-plugin --output .tmp/packages
```

The package command refuses to overwrite an existing archive. Remove or choose a different output directory before rebuilding the same host package. See [contribution rules](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).

## Sponsor

AIEA is free and MIT-licensed, and it stays that way. Sponsorship pays for the
maintainer time behind host verification runs, releases, and documentation — not
for a paid tier, a hosted service, or telemetry.

Sponsor the project on [GitHub Sponsors](https://github.com/sponsors/himanshu231204).

<!-- gumroad-footer -->
---

### More free resources

I share free visual notes, agent skills and guides on AI agents, Google ADK, RAG and LLMs.

[![Gumroad](https://img.shields.io/badge/Gumroad-free_notes_%26_skills-ff90e8?style=flat-square&logo=gumroad&logoColor=white)](https://himanshu231204.gumroad.com) → **[himanshu231204.gumroad.com](https://himanshu231204.gumroad.com)**
