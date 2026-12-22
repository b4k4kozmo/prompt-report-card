# The ten dimensions

Each dimension is scored 0 to 100 by every reviewer. A score describes the user's **typical** prompt, not their best one. Anchors show what a 30, a 60 and a 90 look like. Weights are in `scoring/weights.json`.

Judge structure, not polish. Dictated or voice-typed prompts are full of filler words; that is not a fault. Length is not a virtue either: a long prompt that never says what it wants scores lower than a short one that does.

---

## 1. Clear ask (weight 14)
Can a reader find the one job, without guessing which sentence is the request?

- **30:** The request is buried in the middle or end of a long message, or several asks are mixed together with no order.
- **60:** The ask is findable, but other asks ride along in the same message and their order is unclear.
- **90:** One job per message, or numbered jobs in priority order. The ask is the first or last line, clearly marked.

*Technical name:* bottom line up front (BLUF), task decomposition.

## 2. Finish line (weight 12)
Does the prompt say what "done" looks like, so the model (and the user) can tell when to stop?

- **30:** Goals like "make it better", "make it fun", "fix whatever you can". No way to check.
- **60:** Some asks have a visible result ("send me a link") but unattended or long runs have none.
- **90:** Every job states what will be seen when it is done, and long or unattended runs have a stopping condition and a rule for what to do when stuck.

*Technical name:* acceptance criteria, stopping condition, definition of done.

## 3. Context and intent (weight 10)
Does the model get the why, the audience, the taste and the references it needs?

- **30:** Bare commands with no purpose or audience.
- **60:** Purpose is given; taste and examples are thin.
- **90:** Purpose, audience, constraints and references ("like X, not like Y") are all there, and the reason behind each rule is stated.

*Technical name:* context provision, few-shot by example, rationale for constraints.

## 4. Decisions and priorities (weight 10)
When there is a choice, does the user make it, or give a rule for making it?

- **30:** "Either is fine", "whatever you think", or no order among competing asks.
- **60:** Decides the big calls; small ones are left open with no rule.
- **90:** Picks, with the reason ("pick X because A"), or gives a tie-break rule ("choose whichever is easier to undo"). Says what comes first.

*Technical name:* decision criteria, prioritisation, delegation with a policy.

## 5. Standing rules that stay consistent (weight 8)
Do saved preferences, rules and instructions agree with each other over time?

- **30:** Rules change often and the old version is never retired, so different sessions follow different versions.
- **60:** Rules mostly hold; occasional contradictions get fixed when noticed.
- **90:** A new rule names the rule it replaces. Rules live in one place that every session reads.

*Technical name:* instruction versioning, single source of truth.

## 6. Boundaries and safety (weight 8)
Does the prompt say what not to touch, what needs a check-in, and what must never happen?

- **30:** No limits; agents may change, delete, send or spend whatever they reach.
- **60:** Limits are given for the obvious risks (don't delete, don't send) but not for scope ("don't add features").
- **90:** Each job says what to leave alone, which steps need a yes, and keeps secrets and personal data out of prompts and outputs.

*Technical name:* negative constraints, permission scoping, human-in-the-loop gates.

## 7. Feedback on results (weight 10)
When the user reviews output, is the feedback specific and testable?

- **30:** "This is wrong", "not quite", "try again".
- **60:** Names what is wrong, but not what right looks like.
- **90:** States the expected behaviour precisely enough that a stranger could check it ("the label stays above the button at every screen width").

*Technical name:* observable acceptance criteria in review, bug reports with expected vs actual.

## 8. Checks and verification (weight 10)
Does anything other than the user's own eyes check the work?

- **30:** The user is the only check; nothing is tested or read back.
- **60:** Some read-backs ("show me the plan first") or occasional tests.
- **90:** Plans are confirmed before long runs, automatic checks run on every change, and claims are verified against sources.

*Technical name:* plan confirmation, automated tests, verification steps.

## 9. Reusable systems and orchestration (weight 8)
Does the user turn repeated setup into reusable pieces, and split big work sensibly?

- **30:** Retypes the same setup each time; one long conversation for everything.
- **60:** Some saved instructions or templates; occasional parallel work.
- **90:** Saved instructions, project memory files and small, non-overlapping skills or templates. Big work is split into parallel jobs with clear hand-offs, and the right model size is used for each job.

*Technical name:* persistent instructions, prompt macros, subagents, model routing.

## 10. Aiming AI at the real goal (weight 10)
Is AI being spent on the work that moves the user's actual goal forward?

- **30:** Most effort goes to side projects, tooling or curiosity while the stated goal stalls.
- **60:** The main goal gets attention, but the bottleneck (often the unglamorous part) gets little.
- **90:** Effort tracks the goal's real bottleneck, and AI is used for the parts the user is weakest at, not only the parts they enjoy.

*Technical name:* leverage allocation, bottleneck analysis.

---

### Reviewer notes
- Score from evidence. Each score needs at least two short examples (under 15 words each, trimmed) or a count ("12 of 40 asks had no finish line").
- Score what the user wrote, not what the model managed to do with it. That is the skeptic's job (see `scoring.md`).
- If a dimension has too little evidence, leave it out rather than guess; the formula re-weights the rest.
