# Scoring math

Everything here is computed by `scoring/score.py` from a small JSON file of reviewer scores. The script exists so two runs on the same scores always give the same grades; the judgment lives in the reviewer scores, not in the formula.

## 1. Reviewers

Four reviewers read the same prompts independently. Each writes their scores before seeing anyone else's.

| Reviewer | Lens |
|---|---|
| Craft | Prompt engineering: clarity, structure, finish lines, examples. |
| Agents | Delegation and agent design: hand-offs, boundaries, checks, parallel work, model choice. |
| Goal | A practitioner from the user's own field (a producer, an editor, a lawyer...). Is AI aimed at what pays off? |
| Skeptic | Reads every prompt as literally as a mid-sized model would. Also plays the user's rival (see `rival-lens.md`). |

Each reviewer scores all ten dimensions (0 to 100) where they have evidence.

## 2. Combining reviewers

- **Dimension score** = the median of the reviewers' scores. The median keeps one harsh or generous reviewer from moving the result.
- **Spread** = highest minus lowest score on that dimension. A spread over 15 points means the reviewers read the user differently; the report says so next to that dimension.

## 3. The straight grade

The straight score is the weighted mean of the dimension scores, using the weights in `weights.json` (they sum to 100). If a dimension has no evidence, it is dropped and the remaining weights are rescaled.

The straight grade is judged against good prompting, not against other people. It is deliberately hard: most people land in C or D.

| Score | Grade | | Score | Grade |
|---|---|---|---|---|
| 86–100 | A+ | | 55–59 | C+ |
| 80–85 | A | | 50–54 | C |
| 75–79 | A− | | 45–49 | C− |
| 70–74 | B+ | | 40–44 | D+ |
| 65–69 | B | | 35–39 | D |
| 60–64 | B− | | 30–34 | D− |
| | | | under 30 | F |

## 4. The curve: three populations

Percentiles say how the user compares with other people. **There is no real dataset of prompting skill**, so the curve uses stated assumptions (priors): each population's straight scores are treated as roughly normal with the mean and spread below.

| Population | Who | Mean | SD |
|---|---|---|---|
| General | Everyone who uses an AI chat assistant, including people who ask one-line questions | 35 | 12 |
| Everyday | Regular users of one assistant, weekly or more | 45 | 12 |
| Power | People running agents, automation or multi-step builds daily | 60 | 10 |

`percentile = Φ((score − mean) / sd)`, clamped to 1–99.

The curve grade maps the percentile, not the score:

| Percentile | Curve grade |
|---|---|
| 97+ | A+ |
| 90–96 | A |
| 80–89 | A− |
| 70–79 | B+ |
| 60–69 | B |
| 50–59 | B− |
| 45–49 | C+ |
| 35–44 | C |
| 25–34 | C− |
| 10–24 | D |
| under 10 | F |

The report must always say **which population** each curve grade uses, and that these are estimates from assumed distributions. If you have better evidence (a survey, a team's own scores), replace the priors and say where they came from.

## 5. The skeptic score and the assist gap

- **Unassisted score:** the skeptic re-reads a sample of prompts (at least 20, spread across the time range) and asks: if a literal, mid-sized model read only these words, how much of what the user wanted would come back right? Averaged, that is the unassisted score (0 to 100).
- **Results score (optional):** how good the outcomes actually were, judged from what the user said about them afterwards (accepted, reworked, abandoned).
- **Assist gap** = results − unassisted. A large gap means the model is guessing well on the user's behalf. That is fine on a top model and risky on a cheaper one, and it hides how much the user's own words are carrying.

## 6. Confidence

| Level | When |
|---|---|
| High | 100+ prompts, spread over 7+ days, and no dimension spread above 15 |
| Medium | 30+ prompts and no dimension spread above 25 |
| Low | anything less |

The report states the confidence level, how many prompts were read, over how many days, and what was out of reach (for example, prompts typed into a tool whose history wasn't available).

## 7. Model fit

Some dimensions are about how much the model has to guess: Clear ask, Finish line, Decisions, Standing rules and Boundaries. Their weighted mean is the **clarity score C**.

Each current model gets a tolerance T: how much of a loose prompt's missing clarity it fills in by itself.

`first-try landing % = C + (100 − C) × T`

| Tier | T | Typical model |
|---|---|---|
| frontier | 0.80 | the maker's largest, long-running agent model |
| strong | 0.70 | the main flagship |
| mid | 0.45 | the fast, good-value model |
| small | 0.10 | the smallest, cheapest model |

Model lineups change every few months. The assessing session looks up the current lineup of the models the user actually uses (for Claude, Anthropic's models overview page), assigns tiers from how the maker describes each model, and cites the page. The second number in the report ("with fixes") recomputes C with the level-up targets.

## 8. Level-up projection

Given target scores for the dimensions the user plans to work on, the script recomputes the straight score and lists how many overall points each dimension would add (`(target − now) × weight / 100`). That is the basis of the grade recipe in `level-up.md`.

## 9. Skill plan

Given a list of skills (`name`, `dimension`, `target`, `effort` 1–5, optional `frequent`), the script ranks them and walks the path:

- `points = (target − current) × weight / 100`, where `current` is the dimension's score after the skills already placed in the plan (`points_alone` shows the gain from today's score). A skill that adds nothing once earlier skills land gets a note.
- `payoff` = 5 for 4+ points, 4 for 3+, 3 for 2+, 2 for 1+, else 1; +1 if frequent (max 5)
- `priority = payoff × (6 − effort)`
- The plan is built one skill at a time: the remaining flow skill with the highest priority (from the current scores) goes next. Effort 1–3 are flow skills, placed first; effort 4–5 are stretch skills, placed after them the same way.
- The straight score is recomputed after each skill, in that order, and the script reports where it first reaches the next two grade bands (or the grades listed in `goal_grades`).

See `level-up.md` for how this becomes the cards, the path and the checklist.

## 10. Fun ranks (optional)

A report can translate a percentile into a ladder the user knows (a game's ranks, belt colours, chess ratings). Label it as flavour, not a real ladder.
