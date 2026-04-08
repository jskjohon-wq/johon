# Audit Skills

Evaluate all installed Claude Code skills to determine if each one is necessary, functional, and non-redundant.

## Trigger

Use this skill when the user asks to:
- Audit or evaluate existing skills
- Check which skills are necessary or redundant
- Clean up / review the skills directory
- Assess whether skills are working or broken

## Instructions

1. **Scan the skills directory**
   ```bash
   ls -la ~/.claude/skills/
   ```

2. **For each skill, check:**
   - Is it a valid directory or a broken symlink?
   - Does it have a `SKILL.md` file?
   - What does it do? (read the description from SKILL.md frontmatter or first lines)

3. **Categorize each skill:**
   - ✅ **Active & useful** — has SKILL.md, clear purpose, not duplicated by another skill
   - ⚠️ **Broken** — symlink pointing to a non-existent path, or missing SKILL.md
   - 🔁 **Redundant** — overlaps significantly with another skill (e.g., two design skills that do the same thing)
   - ❓ **Unknown** — directory exists but no SKILL.md and unclear purpose

4. **Output a summary table:**

   | Skill | Status | Reason | Recommendation |
   |-------|--------|--------|----------------|
   | web-access | ✅ Active | Web search + browser automation | Keep |
   | ckm-brand | ⚠️ Broken | Broken symlink → ~/.agents/skills/ckm-brand | Remove or fix |
   | ... | ... | ... | ... |

5. **Ask the user** which broken or redundant skills they want to:
   - Remove (`rm -rf ~/.claude/skills/<name>`)
   - Fix (restore from source)
   - Keep as-is

6. **Execute approved removals** after user confirmation.

## Example Usage

/audit-skills
