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

In Claude Code, from a clone of this repo:

```
Read ASSESS.md and follow it to assess my prompts.
```

In a Claude chat, paste `ASSESS.md` (or link to it) and add your prompts, or let Claude search your past chats if it can.

## What's in here

| Path | What it is |
|---|---|
| `ASSESS.md` | The prompt. Works on its own; uses the files below when they're available. |
| `rubric/dimensions.md` | The ten dimensions, weights, and what a 30, 60 and 90 look like. |
| `rubric/scoring.md` | The math: combining reviewers, grade bands, curve populations, confidence, assist gap, model fit. |
| `rubric/ai-use.md` | How the "how you use AI overall" section is judged. |
| `rubric/rival-lens.md` | The rival's view. |
| `rubric/level-up.md` | Strengths, skill ranking, skill cards, the path to the next two grades, the pre-send checklist and the weekly self-check. |
| `rubric/skills-library.md` | 18 standard habits, each with signs you're close, a drill, how to catch a slip, a milestone, and the technical name. |
| `rubric/fundamentals.md` | Named techniques, in plain words and technical terms. |
| `scoring/score.py` | Turns reviewer scores into grades, percentiles, model fit, a ranked skill plan and the path to the next grades. Standard library only. |
| `scoring/extract_prompts.py` | Pulls your own prompts from Claude Code transcripts, a claude.ai export, or a text file. Reads local files only. |
| `scoring/weights.json` | Weights, grade bands, population priors, model tiers. Edit to taste. |
| `template/report.html` | A plain, phone-first page to start from. |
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

## Test it in two minutes

```
python3 scoring/score.py examples/sample-scores.json
```

You should see a D+ straight grade (44), three curve grades, model fit, and a skill plan that reaches C after two skills and B− after eight. Compare it with `examples/sample-report.md`. Then open `template/report.html` in a browser to see the page layout.

## Credit and license

Made by [b4k4kozmo](https://github.com/b4k4kozmo). MIT license, see `LICENSE`. If you use or adapt it, a link back is appreciated.
