# Level up: strengths, skills and the path to the next grade

The level-up part is the reason most people read a report card. It answers four questions, in this order:

1. **Where do I already excel?** (so practice builds on it)
2. **Which skills would help most, and which are easiest for me right now?**
3. **What's the fastest path to the next grade, and the one after?**
4. **What do I check before I hit send?**

The principle throughout: **go with the flow first.** Start with habits the user is already close to, so practice builds muscle memory instead of fighting it. Harder skills come next, assessed separately, because some of them are necessary even though they're hard.

Here, skills means the person's own habits, not saved Claude skills or tools.

---

## 1. Where you already excel

List 4 to 7 strengths, strongest first. For each:

- **What it is**, in plain words, with evidence (a count, or a short trimmed quote).
- **How rare it is**: which of the three populations would find it unusual.
- **How to use it as a lever**: which weak skill it makes easier. This is the "you're close" line on the skill cards below.

Typical levers:

| If they're strong at... | it makes this easier... | because... |
|---|---|---|
| Specific feedback on results | Finish lines | A finish line is feedback written before the work instead of after |
| Answering questions by number | Numbering their own jobs | Same habit, pointed the other way |
| Giving reasons for rules | Deciding with a reason | Same sentence shape: "X, because A" |
| Planning before building | Read-backs before long runs | One extra line on a habit they already have |
| Saved instructions or templates | Consistent rules | They already have a place for rules; now retire old ones there |
| Rich context and references | Clear ask | The pour is there; only the closing line is missing |

Also list **where they're ahead of most people**: habits that even regular users rarely have. A rival would fear these.

## 2. Pick the skills

Start from `skills-library.md`. Keep every skill that targets a dimension scoring under 70, plus any skill the user named themselves. Aim for 8 to 12. Add skills that aren't in the library when the evidence calls for one.

For each skill, set:

| Field | How |
|---|---|
| Dimension | The one dimension it raises most (the scorer takes one per skill) |
| Target | The dimension score it should reach when the habit sticks (usually +15 to +30, capped at 85) |
| Effort 1–5 | **1** a habit tweak they already do a rough version of; **2** a new habit, no new knowledge; **3** a new habit plus one cleanup or setup session; **4** needs new knowledge (outside their current level); **5** real study or new tools |
| Frequent | true if the pattern it fixes shows up in more than 30% of prompts |
| Closeness evidence | The count or quote that shows they're close (this is what justifies Effort 1) |

Then `score.py` computes for each skill:

- **Points** = (target − current) × weight / 100: overall points it adds to the straight score, counted from where the score stands after the skills ranked before it.
- **Payoff 1–5** from points (4+ → 5, 3 → 4, 2 → 3, 1 → 2, less → 1), plus 1 if frequent (max 5).
- **Priority = Payoff × (6 − Effort).** High payoff and low effort come first.
- **Kind:** effort 1–3 is **flow**; effort 4–5 is **stretch**.

Flow skills are ranked first. Stretch skills are ranked separately and enter the plan after every flow skill, even when their payoff is higher.

A user who names a skill they want to work on gets it in the list, with credit for noticing it. If it's easy, it goes first.

## 3. Write each skill as a card

Every card has:

- **Name**, in plain words.
- **Effort** and **payoff**, with the plain meaning ("a habit tweak", "big payoff").
- **You're close:** the strength or rough version they already have. Required for effort 1 and 2.
- **Why it matters:** the dimension, the points it adds, and what goes wrong without it.
- **Drill:** one concrete thing to do in the next few prompts. Small enough to start today, phrased so it can be done by voice as well as typing.
- **Catch and correct:** the signal that they slipped and the one-line correction. Sending the correction one message later counts as practice, which keeps the habit from feeling like a test.
- **Technical version** (collapsed): the proper name, so they can look it up.

### Stretch skills

Stretch skills (effort 4–5) get the same card plus:

- **Why it's necessary anyway:** what stays capped without it.
- **Scaffolded first step:** a version where AI does the hard part and explains it in one line, so the user learns by reading results before doing it themselves (for example: "ask for one automated check per fix, and read only its name").
- **When to start:** after which flow skills, or which grade.

## 4. The fastest path to the next two grades

`score.py` walks the ranked list (flow first, then stretch) and recomputes the straight score after each skill, so the report can say: "You reach B after skills 1 to 3, and B+ after skill 6."

Write the path as **steps**:

| Field | Content |
|---|---|
| Step name | "Week 1: C+ to B" |
| Skills | Which cards, and which one to start with |
| Projected grade | The score and grade after the step, from `score.py` |
| You'll know when | 1 to 3 milestones the user can count without a tool, such as "10 work messages in a row with an Ask line" or "three days with no status check-ins" |
| Rough timing | Weeks, not days. One to two weeks per step is typical. Line it up with real events the user mentioned (a deadline, a busy week) when it helps |

Then show a **grade recipe**: a bar per dimension, solid for today and a faint bar for the target. It shows at a glance that the climb comes from the low bars, where each point is cheap.

If the targets can't reach the next grade, say so, and say which target would have to rise.

## 5. The pre-send checklist

Give the user a check they can run in their head in ten seconds before sending a work message:

1. One job, or numbered jobs?
2. Did I say the ask?
3. Did I say what done looks like?
4. Did I say what not to touch?
5. If I left a choice, did I give the reason to pick by?

**Four or five yeses is a B-grade message.** For long or unattended runs, add three more:

6. Did I ask for the plan back first?
7. Does it know when to stop, and what to do when stuck?
8. Does it know where to put questions instead of stopping?

Tailor the wording to the user's weakest dimensions, but keep it to five lines (eight for long runs).

## 6. The weekly self-check

A small table the user fills in once a week: take the last 10 work messages and count how many passed the checklist. Plus one line per milestone: done or not yet. This keeps progress visible without re-running the whole assessment.

| Week | Messages passing (of 10) | Milestones hit |
|---|---|---|
| 1 | | |
| 2 | | |

## 7. Re-test

Re-run the full assessment on **new prompts only** after 2 to 4 weeks, with the same weights and population priors. Report the change per dimension, and which skills stuck, not just the new grade.
