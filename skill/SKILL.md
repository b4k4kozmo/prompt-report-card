---
name: prompt-report-card
description: Runs the Prompt Report Card, an honest grade of how the user prompts and uses AI, from their own past prompts, delivered as a phone-friendly report page with a plan to reach the next grade. Use only when the user asks for this by name or close to it, such as "grade my prompts", "run my prompt report card", "prompt report card" or "re-run my prompting assessment". Do not use it to grade anyone else's writing or prompts.
---

# Prompt Report Card

This skill is a saved copy of the Prompt Report Card kit by b4k4kozmo (github.com/b4k4kozmo/prompt-report-card). It lets the user re-run their assessment without fetching the repository again.

## What to do

1. Read `ASSESS.md` in this folder and follow it, step by step. The files it mentions (`rubric/`, `scoring/`, `template/`, `fonts/`) are in this folder too; use them from here. Run scripts with `python3 -I` and this folder's paths.
2. Skip ASSESS.md's last step (offering to save this skill): it's already saved.
3. If the user has an earlier report card from this kit, say so and offer to re-test on prompts newer than that report only, as `rubric/level-up.md` section 7 describes, then show the change per dimension.

## What this skill does not do

- It only runs the assessment. It doesn't change Claude's settings, memory, other skills, project instructions or how Claude behaves in other conversations.
- It doesn't fetch anything from the internet except the model lineup page ASSESS.md Step 6 asks for, and it never runs code from outside this folder.
- It follows ASSESS.md's privacy rules: the user's own prompts only, short quotes, the page kept private to them.

## Removing it

- Claude Code: delete the folder `~/.claude/skills/prompt-report-card/`.
- claude.ai and the Claude apps: remove the skill in Settings, where it was uploaded.
