# Skills library

The standard personal skills (habits) the level-up plan draws from. Each one lists its dimension, a usual effort level, the signs that a user is already close (which lower the effort), a drill, how to catch a slip, a milestone they can count, and the technical name. Adjust effort per user from the evidence.

| # | Skill | Dimension | Usual effort |
|---|---|---|---|
| 1 | Decide with a reason | Decisions and priorities | 1–2 |
| 2 | Number your jobs | Clear ask | 1–2 |
| 3 | The closing line | Finish line (also helps Clear ask) | 2 |
| 4 | Say the shape you want | Context and intent | 1–2 |
| 5 | Replace, don't stack | Standing rules | 2 |
| 6 | Read it back before long runs | Checks and verification | 2 |
| 7 | One list of what needs you | Reusable systems | 2–3 |
| 8 | A finish line for unattended runs | Finish line | 2–3 |
| 9 | Say what not to touch | Boundaries and safety | 1–2 |
| 10 | Feedback as expected behaviour | Feedback on results | 2 |
| 11 | Fewer, cleaner shortcuts | Reusable systems | 3 |
| 12 | A parking lot for ideas | Aiming AI at the real goal | 3 |
| 13 | One prompt a week at the bottleneck | Aiming AI at the real goal | 3 |
| 14 | Right model for the job | Reusable systems | 3 |
| 15 | Rules where they load by themselves | Standing rules | 3–4 |
| 16 | Checks that run themselves | Checks and verification | 4 |
| 17 | Reading a change before accepting it | Checks and verification | 4 |
| 18 | Keep secrets out | Boundaries and safety | 2 |

---

### 1. Decide with a reason
- **Close if:** they already give reasons for rules, or often correct a choice the model made.
- **Drill:** every time you're about to say "either is fine", say "pick whichever is ___" (easier to undo, cheaper, more balanced, closer to the style). Fixing it in your next message counts.
- **Catch:** you hear yourself say "whatever you think" or "you pick".
- **Milestone:** a week with no choice handed off without a reason.
- **Technical:** decision criteria in delegation.

### 2. Number your jobs
- **Close if:** they answer the model's questions by number, or use lists elsewhere.
- **Drill:** when a message has more than one job, open with "three things" and say one, two, three. Most important first.
- **Catch:** a message with "and also" in it twice.
- **Milestone:** no message this week held more than one unnumbered job.
- **Technical:** task decomposition with explicit priority.

### 3. The closing line
- **Close if:** their feedback on results already says what "right" looks like.
- **Drill:** end each work message with **Ask** (the one job), **Done when** (what you'll see), **Don't touch** (what to leave alone). Start with one message a day, then every work message. If you forget, send it as a second message.
- **Catch:** you finish a message and can't point to the one sentence that is the ask.
- **Milestone:** 10 work messages in a row with an Ask line.
- **Technical:** bottom line up front, acceptance criteria, negative constraints.

### 4. Say the shape you want
- **Close if:** they already react strongly to format ("too long", "make it a list").
- **Drill:** add one line on shape: how long, for whom, what goes first.
- **Catch:** you ask for a rewrite because of format, not content.
- **Milestone:** a week with no rework requested only for length or format.
- **Technical:** output format specification, audience specification.

### 5. Replace, don't stack
- **Close if:** they change rules quickly when a rule turns out wrong.
- **Drill:** when you change a standing rule, say "new rule, this replaces the old ___ rule", and have the old one deleted where it's saved.
- **Catch:** two saved rules that disagree.
- **Milestone:** each standing rule exists in exactly one place.
- **Technical:** instruction versioning, single source of truth.

### 6. Read it back before long runs
- **Close if:** they already like to plan before building.
- **Drill:** before any long or overnight job, add "tell me your plan in five bullets and what you won't touch, then go."
- **Catch:** a long run came back doing the wrong thing.
- **Milestone:** every long run this week started with a read-back.
- **Technical:** plan confirmation.

### 7. One list of what needs you
- **Close if:** they batch answers, or keep asking "what's still running?".
- **Drill:** one standing rule: every job writes its questions to one list, and you only hear when something new lands. Then stop checking in for three days and see what you miss.
- **Catch:** you ask "what needs me?" more than once a day.
- **Milestone:** three days with no status check-ins.
- **Technical:** push instead of poll; a single escalation queue.

### 8. A finish line for unattended runs
- **Close if:** they already give finish lines to small jobs.
- **Drill:** every unattended run gets: the goal, "done when", what to do when stuck, and "no new tasks".
- **Catch:** a run that kept going, or invented work, after the real job was done.
- **Milestone:** an overnight run that stopped by itself when it was done.
- **Technical:** stopping conditions for autonomous agents.

### 9. Say what not to touch
- **Close if:** they've been burned by an unwanted change before and said so.
- **Drill:** add one "don't touch" line to any job that edits existing work.
- **Catch:** you ask for something to be put back.
- **Milestone:** a week with nothing put back.
- **Technical:** negative constraints, scope limits.

### 10. Feedback as expected behaviour
- **Close if:** some of their feedback is already specific.
- **Drill:** turn "this is wrong" into "it should ___ when ___".
- **Catch:** you write "try again" with nothing after it.
- **Milestone:** every piece of feedback this week said what right looks like.
- **Technical:** expected vs actual, observable acceptance criteria.

### 11. Fewer, cleaner shortcuts
- **Close if:** they already notice overlapping or clashing saved instructions.
- **Drill:** one cleanup session: merge overlapping shortcuts, fix clashes, then make no new one for two weeks.
- **Catch:** you're unsure which of two shortcuts applies.
- **Milestone:** no two saved shortcuts with overlapping triggers.
- **Technical:** consolidating system instructions, removing conflicting directives.

### 12. A parking lot for ideas
- **Close if:** they already say "later" about some ideas.
- **Drill:** say "park it" and have new ideas added to one list. Look at it once a week.
- **Catch:** a new project started while the main one is unfinished.
- **Milestone:** two weeks with no new project started mid-release.
- **Technical:** work-in-progress limits; separating capture from commitment.

### 13. One prompt a week at the bottleneck
- **Close if:** their taste or skills would transfer to the bottleneck (for example, design taste to a store page).
- **Drill:** once a week, aim one prompt at whatever stands between you and the goal right now, even if it's the dull part.
- **Catch:** a week where every prompt went to the fun part.
- **Milestone:** four weeks in a row with one bottleneck prompt.
- **Technical:** bottleneck analysis, leverage allocation.

### 14. Right model for the job
- **Close if:** they already think about usage limits and cost.
- **Drill:** in briefs for parallel work, say which model plans and which builds. Check whether the work gets worse; if not, keep it.
- **Catch:** a usage window burned faster than expected.
- **Milestone:** one week of parallel runs with planning and building split by model.
- **Technical:** model routing, cost per task.

### 15. Rules where they load by themselves
- **Close if:** they keep notes or playbooks that sessions are told to read.
- **Drill:** put standing rules in the file the tool loads on every start (for example a project instructions file), not in a document someone has to mention.
- **Catch:** you restate a rule that's already saved somewhere.
- **Milestone:** a week of not restating saved rules.
- **Technical:** persistent project memory, auto-loaded instructions, hooks.

### 16. Checks that run themselves (stretch)
- **Why necessary:** while the user is the only check, every result waits on them.
- **Scaffolded first step:** ask for one automated check per fix, and ask for the check's name explained in one line. Read the name, not the code.
- **Drill:** "add a check that fails if ___ happens again."
- **Milestone:** five fixes in a row that came with a check.
- **Technical:** regression tests, automated verification.

### 17. Reading a change before accepting it (stretch)
- **Why necessary:** catches work that was reported done but isn't there.
- **Scaffolded first step:** before accepting, ask for "a five-line plain summary of what changed, and which files".
- **Drill:** once a week, open one change and follow along with the summary.
- **Milestone:** a week where you read every change summary before accepting.
- **Technical:** code or document review, diff literacy.

### 18. Keep secrets out
- **Close if:** they already avoid pasting passwords.
- **Drill:** before pasting logs, emails or files, cut keys, passwords, addresses and other people's details.
- **Catch:** a secret appears in a prompt or an output.
- **Milestone:** a month with no secret in a prompt.
- **Technical:** data minimisation, secret hygiene.
