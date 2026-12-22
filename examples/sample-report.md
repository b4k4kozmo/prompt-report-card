# Sample report card (made-up user)

This is what an assessment of `sample-prompts.md` looks like, written as plain text. A real run turns this into a page with bars, collapsible technical notes and an optional Listen button. Numbers come from `python3 scoring/score.py examples/sample-scores.json`.

**Verdict:** Great taste, loose asks. You describe the feeling you want better than most people, then leave the model to guess what to do with it.

## Grades

| | Grade | Detail |
|---|---|---|
| Straight grade | **D+** | 44 / 100, judged against good prompting |
| Curve, everyone who uses an AI assistant | **B+** | about the 77th percentile |
| Curve, regular users of one assistant | **C+** | about the 47th percentile |
| Curve, daily agent power users | **F** | about the 5th percentile |
| Unassisted (literal reading) | **D** | 38 / 100 |
| Confidence | **Low** | only 15 prompts over 6 days |

The curve grades use assumed distributions, not real data. Nobody has a percentile table for prompting.

## The big idea

You're good at the mood board and skip the work order. "Warm, hand-drawn, farmhouse kitchen" tells the model exactly how it should feel. "Make the homepage better" tells it nothing about what to do. One closing line on each message fixes most of this: **Ask** (the one job), **Done when** (what you'll see), **Don't touch** (what to leave alone).

<details><summary>Technical version</summary>
Strong context provision (67.5) with weak bottom-line-up-front (40), acceptance criteria (30) and decision criteria (30). Assist gap 24 points: results 62 vs unassisted 38, so the model is filling in about a quarter of the intent.
</details>

## Report card

| Dimension | Score | Note |
|---|---|---|
| Context and intent | 67.5 | reviewers split by 15 |
| Feedback on results | 57.5 | reviewers split by 15 |
| Aiming AI at the real goal | 57.5 | |
| Boundaries and safety | 45 | |
| Reusable systems | 45 | |
| Clear ask | 40 | reviewers split by 15 |
| Checks and verification | 37.5 | |
| Standing rules | 32.5 | |
| Finish line | 30 | |
| Decisions and priorities | 30 | |

## Where you excel
- **Your best bug report is a spec.** The pickup-date note says exactly what should happen (Tuesday to Saturday, 8 AM to 2 PM, 48 hours ahead), so anyone could test it. Unusual among regular users. *Makes easier:* finish lines, because a finish line is this same note written before the work.
- **You ask for the plan first.** "Don't build anything yet... tell me what you won't touch" is plan confirmation with a boundary, a habit most people skip. *Makes easier:* read-backs before big jobs.
- **You give reasons.** "Under 200 words, because people read it on their phones" lets the model handle cases you didn't list. *Makes easier:* deciding with a reason, which is the same sentence shape.
- **You know the feeling you want.** "Hand-drawn menu boards, cream and brown, farmhouse kitchen" is richer context than most people give. *Makes easier:* the closing line, since the hard part (the pour) is already there.

**Ahead of most people:** asking for a plan with limits before building, and one fully testable bug report. A rival would worry if those became habits.

## Weak
- **Several jobs in one message.** One message holds a site fix, newsletter ideas, a legal question and a photo. Number them or split them.
- **No finish line.** "Make the homepage better", "make the captions fun".
- **Rules that flip.** Newsletters went from "under 200 words" to "make them longer" without saying the old rule is gone.
- **Handing off choices.** "Either font is fine" and "whatever you think" leave the model with no rule to pick by.

## Top 5 fixes

1. **Seal each message.** Before: "make the homepage better". After: "Homepage. Ask: make the hours and the cake order button visible without scrolling on a phone. Done when both show on a small screen. Don't touch the menu."
2. **Decide, with a reason.** Before: "either font is fine". After: "Use the rounder font, because it matches the hand-drawn boards."
3. **Retire the old rule.** Before: "actually make the newsletters longer". After: "New newsletter rule, replacing the 200-word one: up to 400 words, one story each."
4. **One job per message, or numbered.** Before: "fix whatever's broken, and also three newsletter ideas, and the cookie banner, and the blurry photo". After: "Three jobs, in order: 1. cookie banner, check if we need one and why. 2. replace the blurry about photo. 3. three newsletter ideas."
5. **One list of what's open.** Before: "is the site done? what's still running?". After: "Keep one list of open questions and unfinished jobs, and only message me when something new lands on it."

## Level up

**Start here: decide with a reason.** Whenever you're about to write "either is fine", write "pick X, because A" instead. You already give reasons for your rules, so this is the same habit pointed at choices. Catching it one message later counts.

### Your grade, as a recipe
Solid is today, the second number is the target once the skills below stick. The climb comes from the low bars, where each point is cheap.

| Dimension (weight) | Now | Target |
|---|---|---|
| Clear ask (14) | 40 | 60 |
| Finish line (12) | 30 | 55 |
| Context and intent (10) | 67.5 | 67.5 |
| Decisions and priorities (10) | 30 | 60 |
| Standing rules (8) | 32.5 | 55 |
| Boundaries and safety (8) | 45 | 65 |
| Feedback on results (10) | 57.5 | 75 |
| Checks and verification (10) | 37.5 | 65 |
| Reusable systems (8) | 45 | 60 |
| Aiming AI at the goal (10) | 57.5 | 70 |

All targets reached: **63.1, B−**.

### Flow skills, best first
Effort 1 is a habit tweak, 5 is real study. Priority = payoff × (6 − effort).

| # | Skill | Effort | Payoff | Points | Priority |
|---|---|---|---|---|---|
| 1 | Decide with a reason | 1 | 5 | +3.0 | 25 |
| 2 | The closing line | 2 | 5 | +3.0 | 20 |
| 3 | Number your jobs | 2 | 4 | +2.8 | 16 |
| 4 | Say what not to touch | 1 | 2 | +1.6 | 10 |
| 5 | Feedback as expected behaviour | 1 | 2 | +1.8 | 10 |
| 6 | Read it back before big jobs | 1 | 2 | +1.2 | 10 |
| 7 | Replace, don't stack | 2 | 2 | +1.8 | 8 |
| 8 | One list of what needs you | 2 | 2 | +1.2 | 8 |
| 9 | One prompt a week at the bottleneck | 3 | 2 | +1.2 | 6 |

**1. Decide with a reason** (a habit tweak, big payoff)
- *You're close:* you already explain your rules ("because people read it on their phones").
- *Why it matters:* "either font is fine" and "whatever you think" leave the model guessing. Decisions is your lowest bar with Finish line.
- *Drill:* swap "either is fine" for "pick whichever ___" (matches the hand-drawn boards, is easier to read on a phone).
- *Catch and correct:* you hear "you pick". Send "Actually, pick the rounder one, because it matches the boards."

**2. The closing line** (new habit, big payoff)
- *You're close:* your about-page message already has a Done when and a Don't touch.
- *Why it matters:* most of your asks ("make the homepage better") have no finish line, so you can't tell when they're done.
- *Drill:* end each work message with Ask, Done when, Don't touch. One message a day this week, then every work message.
- *Catch and correct:* you can't point to the one sentence that's the ask. Send the closing line as a second message.

**3. Number your jobs** (new habit, good payoff)
- *You're close:* you asked for "five bullets" yourself, so you think in lists.
- *Why it matters:* one message held a site fix, newsletter ideas, a legal question and a photo.
- *Drill:* when there's more than one job, open with "three things" and number them, most important first.
- *Catch and correct:* "and also" appears twice. Resend as a numbered list.

Skills 4 to 9 follow the same pattern; see `rubric/skills-library.md` for their drills.

### Stretch skill, assessed separately

**Checks that run themselves** (effort 4, payoff 2, +1.5 points after the read-back skill, +2.8 on its own)
- *Why it's necessary anyway:* the order form broke twice, and you only found out by trying it. Without an automatic check, you stay the only tester.
- *Scaffolded first step:* for each fix to the order form, ask "add a check that fails if this breaks again, and tell me its name in one line." Read the name, not the code.
- *When to start:* after the closing line is a habit (week 3).

### The fastest path
1. **Week 1: D+ to C.** Skills 1 and 2. Projected 50.0. *You'll know when:* no choice handed off without a reason this week, and 5 messages in a row with an Ask line.
2. **Weeks 2 to 3: C to C+.** Skills 3 to 6. Projected 57.4. *You'll know when:* no message held more than one unnumbered job, and every big job started with a read-back.
3. **Weeks 3 to 4: C+ to B−.** Skills 7 and 8. Projected 60.4. *You'll know when:* each newsletter rule exists in one place, and three days without asking "what's still running?".
4. **After that: toward B.** Skill 9 and the stretch skill take you to about 63; a B (65) needs Clear ask and Finish line pushed to about 70.

### Before you send
1. One job, or numbered?
2. Did I say the ask?
3. Did I say what done looks like?
4. Did I say what not to touch?
5. If I left a choice, did I give the reason?

Four or five yeses is a B-grade message. For big jobs, also ask for the plan back first.

### Weekly self-check
| Week | Messages passing (of last 10) | Milestones hit |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |

Re-run the assessment on new prompts only in 2 to 4 weeks.

## How you use AI overall
**Mostly on target.** About 45% of effort goes to the website, 25% to the newsletter, 20% to social captions, 10% to admin (±10 each). The goal is more pickup orders; the bottleneck is the order form, which gets about a fifth of the effort. Missing uses: turning past customer questions into an FAQ, a monthly order report, and drafting replies to reviews.

## Per model (first-try landing, now → with fixes)

| Model tier | Now | With fixes |
|---|---|---|
| Frontier | 87% | 92% |
| Flagship | 81% | 88% |
| Fast | 64% | 77% |
| Small | 42% | 63% |

Your loose asks land on the big models because they guess well. On the fast and small models the guessing runs out, and the closing line matters most there.

## The rival's view
- **Expects you to fail at:** finishing anything with no finish line; keeping rules straight across months.
- **Fears you'll get great at:** writing every bug report like the pickup-date one; asking for the plan first on every big job.
- **Hopes you never pick up:** the closing line on every message.

## How this was graded
Four reviewers (craft, agents, a small-business owner, a skeptic who also played the rival) scored 15 made-up prompts independently. Scores combined by median; see `rubric/scoring.md`.
