# Skill Creator

Use this skill to create new Claude Code skills (custom slash commands).

## Trigger

Use when the user asks to:
- Create a new skill / slash command
- Build a custom command for Claude Code
- Add a new capability as a reusable skill

## What is a Skill?

A skill is a directory inside `~/.claude/skills/<skill-name>/` containing a `SKILL.md` file. When a user types `/<skill-name>`, Claude reads the `SKILL.md` and follows the instructions inside it.

## How to Create a Skill

### Step 1 – Gather requirements

Ask the user:
1. What should the skill be named? (lowercase, hyphens only, e.g. `my-skill`)
2. What should it do? (one-sentence description)
3. When should it trigger? (what user phrases activate it)
4. What steps should it perform?

### Step 2 – Create the skill directory and SKILL.md

Create the directory:
```
~/.claude/skills/<skill-name>/
```

Write a `SKILL.md` with this structure:

```markdown
# <Skill Name>

<One-line description of what this skill does.>

## Trigger

Use this skill when the user asks to: ...

## Instructions

<Step-by-step instructions for Claude to follow when this skill is invoked.>

## Example Usage

/<skill-name> <example arguments>
```

### Step 3 – Confirm with user

Tell the user:
- The skill name and how to invoke it (`/<skill-name>`)
- What it does
- Any arguments it accepts

## Example

To create a skill that summarizes git diffs:

```
~/.claude/skills/summarize-diff/SKILL.md
```

```markdown
# Summarize Diff

Summarizes the current git diff in plain English.

## Trigger

Use when user types /summarize-diff

## Instructions

1. Run `git diff` to get the current changes
2. Analyze the diff
3. Write a plain-English summary grouped by file
4. Highlight any potentially risky changes
```
