# Prompt Report Card

*By [b4k4kozmo](https://github.com/b4k4kozmo)*

An honest, repeatable way to grade how you prompt AI and how you use it, delivered as a page you can read on your phone.

Point Claude at this repository (or just at `ASSESS.md`) and it reads your own past prompts, has four independent reviewers score them on ten dimensions, and builds a report card: a straight grade, curve grades against three kinds of users, where you already excel and where you're weak (with evidence), before-and-after rewrites of your real prompts, how your style lands on each current model, and a rival's-eye view.

Then it tells you how to get better, in the order that's easiest for you:

- **Your skills ranked by payoff and effort**, starting with habits you already do a rough version of, each with a drill and a way to catch yourself slipping.
- **Harder but necessary skills**, assessed separately, each with a first step where AI does the hard part and explains it.
- **The fastest path to your next two grades**, with the projected score after each step and milestones you can count yourself.
- **A ten-second checklist** to run before you send, and a weekly self-check.

## How to use it

Wherever you talk to Claude, say:

```
Read ASSESS.md from github.com/b4k4kozmo/prompt-report-card and follow it to assess my prompts.
```

Claude maps every place you prompt it, gathers as much history as it can reach, and says on the page which sources it covered and which it couldn't.

| Where you run it | What it can read |
|---|---|
| **Claude Code** (terminal, desktop app or IDE), from a clone of this repo | Every Claude Code transcript on that machine, via `scoring/extract_prompts.py ~/.claude/projects`. Run it on each machine you use and merge the files: the script dedupes. |
| **Claude Code on the web / cloud sessions** | That session's own history, plus any sessions its tools can list or search. |
| **claude.ai** (web, desktop or mobile) | Past chats it can search. For everything, export your data (Settings, Privacy, Export data) and give it `conversations.json`. |
| **A project or coordinator chat** (for example Claude Duet) | The whole timeline and its threads, plus sessions on your other devices if its tools reach them. |
| **The API** | Your own logs of the messages and system prompts you wrote, converted to one JSON line per prompt. |
| **Anywhere else** | Prompts you paste, or a text file with one prompt per paragraph. |

The more sources it can reach, the firmer the grades. Prompts typed into a tool that doesn't keep history can't be read, and the report says so.

## Share your grade

The report page has a **Copy grade line** button: one sentence with your grade, one curve grade and your first habit, with nothing private in it, ready to paste into a post or a message. To share the whole report, use the page's own Share option or a screenshot. Nothing is ever sent anywhere by the kit itself.

## Remember it as a skill (optional)

At the end of a run, Claude offers once to save the kit as a skill, so next time you can just say **"grade my prompts"** or **"run my prompt report card"** without linking this repo again. It only does this if you say yes, and the skill only runs the assessment: it doesn't change anything else about how Claude works.

- **Claude Code:** it saves a folder at `~/.claude/skills/prompt-report-card/`. To remove it, delete that folder.
- **claude.ai and the Claude apps:** Claude hands you a zip to upload in Settings, where skills are added. Remove it there.

You can also install it yourself: copy `skill/SKILL.md`, `ASSESS.md` and the `rubric`, `scoring`, `template` and `fonts` folders into one folder named `prompt-report-card` in your skills folder. As with any skill, read it before you install it: `skill/SKILL.md` is short.

## What's in here

| Path | What it is |
|---|---|
| `ASSESS.md` | The prompt. Works on its own; uses the files below when they're available. |
| `rubric/dimensions.md` | The ten dimensions, weights, and what a 30, 60 and 90 look like. |
| `rubric/scoring.md` | The math: combining reviewers, grade bands, curve populations, confidence, assist gap, model fit. |
| `rubric/ai-use.md` | How the "how you use AI overall" section is judged. |
| `rubric/rival-lens.md` | The rival's view. |
| `rubric/reviewer-brief.md` | A ready-made brief for each of the four reviewers, and the JSON they write back. |
| `rubric/level-up.md` | Strengths, skill ranking, skill cards, the path to the next two grades, the pre-send checklist and the weekly self-check. |
| `rubric/skills-library.md` | 18 standard habits, each with signs you're close, a drill, how to catch a slip, a milestone, and the technical name. |
| `rubric/fundamentals.md` | Named techniques, in plain words and technical terms. |
| `scoring/score.py` | Turns reviewer scores into grades, percentiles, model fit, a ranked skill plan and the path to the next grades. Standard library only. |
| `scoring/extract_prompts.py` | Pulls your own prompts from Claude Code transcripts, a claude.ai export, a text file, or prompt files gathered elsewhere, then merges, dedupes and counts them. Reads local files only. |
| `scoring/weights.json` | Weights, grade bands, population priors, model tiers. Edit to taste. |
| `template/report.html` | A phone-first page with a place for every section, in the Kami 16 palette with the Valley Creek pixel font for headings. One file. |
| `skill/SKILL.md` | The optional skill: lets you say "grade my prompts" later without the repo. |
| `fonts/ValleyCreek.woff2` | The heading font, by b4k4kozmo (also embedded in the template). |
| `examples/` | Fifteen made-up prompts, their scores, and the report they produce. |

Try the scorer on the example:

```
python3 scoring/score.py examples/sample-scores.json
```

## What it can't do

- **The curve is an estimate.** There is no real dataset of prompting skill. Percentiles come from stated assumptions about three populations (`scoring/weights.json`). The report says so, and you can replace the priors.
- **It only sees what it can read.** Prompts typed into tools that don't keep history are left out, and the report lists what was out of reach.
- **Reviewers are the same model wearing different hats.** Independent scoring and medians reduce the bias; they don't remove it. The spread between reviewers is shown so you can see where they disagreed.
- **It grades prompts, not people.** It says nothing about character, intelligence or personal life, and keeps private details off the page.
- **Model fit goes stale.** Lineups change every few months, so the assessing session looks up the current models and cites its sources each time.

## Privacy

Your prompts stay with you. `extract_prompts.py` only reads local files. `ASSESS.md` tells Claude to quote sparingly (15 words max, no secrets or personal details), to keep other people's messages out of the scoring, and to publish the page privately to you.

## Method notes

The method started as a one-off report card and was turned into a reusable kit. These were added to make it repeatable and fair:

- A fixed scoring formula and script, so the same scores always give the same grades.
- Three curve populations, including everyone who uses an AI assistant, with the assumptions written down.
- Two new dimensions: **Decisions and priorities** (deciding, or giving a rule to decide by) and **Boundaries and safety** (what not to touch, what needs a yes, keeping secrets out).
- Independent reviewers combined by median, with the spread shown.
- A confidence level based on how many prompts were read, over how long, and how much reviewers agreed.
- An evidence rule: every score needs at least two examples or a count.
- Calibration anchors (30 / 60 / 90) for each dimension.
- A level-up method: strengths used as levers, a library of 18 habits, priority = payoff × (6 − effort), flow skills before stretch skills, a computed path to the next two grades, a pre-send checklist, a weekly self-check, and a re-test on new prompts only.

What's new in this version:

- Gathering covers every kind of Claude (Code on each machine, cloud sessions, claude.ai, coordinator and project chats, the API) and collects everything reachable by default; the report lists sources covered and not covered, and which dimensions lean on less evidence.
- The goal question no longer stops a run: a goal the user already stated is used, and an unattended run infers and labels it.
- Reviewers get the same prompts file and a ready-made brief (`rubric/reviewer-brief.md`), with a sampling rule for very large histories.
- Each skill is scored on one dimension, and the skill plan counts points from the running score, so two skills on the same dimension aren't counted twice.
- "Days" is defined as the calendar span from first to last prompt.
- The model lookup uses the models the user actually uses, from the maker's own page.
- The template now has every section in Step 9 (fundamentals, redundant habits, strong users, how you use AI, the rival's view, reviewer spread, the long-run checklist and an optional Listen button).

## Test it in two minutes

```
python3 scoring/score.py examples/sample-scores.json
```

You should see a D+ straight grade (44), three curve grades, model fit, and a skill plan that reaches C after two skills and B− after eight. Compare it with `examples/sample-report.md`. Then open `template/report.html` in a browser to see the page layout.

## Credit and license

Made by [b4k4kozmo](https://github.com/b4k4kozmo). MIT license, see `LICENSE`. If you use or adapt it, a link back is appreciated.
