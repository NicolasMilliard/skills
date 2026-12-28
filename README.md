# Agent skills

Reusable skills for Codex and Claude Code. The examples below use [SDD](skills/sdd/SKILL.md).

## Install

From your target project's root, link the skill using the absolute path to your local clone.

```sh
# Codex
mkdir -p .agents/skills
ln -s /path/to/this-repo/skills/sdd .agents/skills/sdd

# Claude Code
mkdir -p .claude/skills
ln -s /path/to/this-repo/skills/sdd .claude/skills/sdd
```

## Test

Start a fresh session in the target project. Enter `$sdd` in Codex or `/sdd` in Claude Code. The agent should ask what you want to accomplish.
