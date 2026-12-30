# Agent skills

Reusable skills for Codex and Claude Code, managed with [skills.sh](https://skills.sh).

## Installation

### Project

Run from your project's root:

```sh
npx skills add NicolasMilliard/skills --skill sdd
```

### Global

```sh
npx skills add NicolasMilliard/skills --skill sdd --global
```

## Update

```sh
npx skills update
```

## Usage

Start a new session and invoke the [SDD](skills/sdd/SKILL.md) skill:

- **Codex:** `$sdd`
- **Claude Code:** `/sdd`

## Skill security scans

From the repository root, store your Snyk API token locally using zsh. The prompt hides the key and the file stays in Git's private directory, outside the skill being scanned.

```zsh
mkdir -p .git/snyk
(umask 077; read -rs 'token?Snyk API token: ' && print -rn -- "$token" > .git/snyk/token)
```

With [uv](https://docs.astral.sh/uv/) installed, scan SDD and its bundled references. Agent Scan sends skill content to Snyk for analysis.

```sh
SNYK_TOKEN="$(cat .git/snyk/token)" uvx snyk-agent-scan@0.5.17 skills/sdd/SKILL.md
```

The version pin preserves W011 reporting. Review the JSON reporting code when migrating to the newer risk-indicator format. [Snyk Agent Scan CLI documentation](https://github.com/snyk/agent-scan/blob/main/docs/cli-reference.md)

For CI, add an Actions repository secret named `SNYK_TOKEN` under **Settings → Secrets and variables → Actions**. The advisory workflow scans each changed directory under `skills/` once, including changes to references. See the run's annotations and job summary for findings and incomplete scans. Pull requests without access to the secret, including ordinary fork PRs, report unavailable coverage.
