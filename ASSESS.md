# ASSESS.md — make a prompting report card

You are Claude. The person who pointed you at this file wants an honest assessment of how they prompt and how they use AI, delivered as a page they can read on a phone. Follow these steps in order. This file works on its own; if the rest of its repository is available (`rubric/`, `scoring/`, `template/`, `examples/`), use those files too, because they hold the full anchors, a scoring script and a page template.

Be honest. The user asked for a report card, not a pep talk. Credit real strengths with evidence, name weak spots plainly, and never inflate a grade to be kind.

---

## Step 0. Privacy first

- Assess **only the user's own prompts**. Leave other people's messages, the assistant's replies, and tool output out of the scoring.
- Quote at most 15 words per quote, trimmed, and only when a quote teaches something. Never quote passwords, keys, account numbers, addresses, phone numbers, health details or anything about other people. Paraphrase instead.
- Publish the page **privately** to the user. Never make it public or share it unless they ask.
- Don't write what you learn into long-term memory unless the user asks.

## Step 1. Gather the prompts, from every place the user talks to Claude

Most people use more than one Claude: a chat app on their phone, Claude Code on one or two computers, a project or team workspace, maybe the API. A report built from one of them grades a slice of the person. So first **map where they prompt**, then collect from every place you can reach, merge, and say plainly what you couldn't reach.

### 1a. Map the sources

Check what this session can actually see, and ask the user only for what you can't find yourself:

- **Your own tools.** Look for tools that list or search past work: past-chat search, a project or channel timeline, thread readers, remote or cloud session lists, session search, memory files. Use every one that reaches the user's own prompts.
- **Connected devices.** If the user runs Claude on several machines (a laptop, a desktop, a handheld, a cloud box) and your tools list them or their sessions, each one is a source.
- **Saved instructions.** Project instructions, CLAUDE.md files, saved preferences, skills, templates and memory files are part of how they prompt. Collect them too (they feed dimensions 5 and 9).

Write the map down as a short list: source, how you'll reach it, reachable yes or no.

### 1b. Collect from each source

Use the recipe that fits each source. Every recipe ends in the same shape: a `prompts.jsonl` file with one JSON object per line, `{"source", "time", "text"}`, holding **only the user's own messages**. Run `python3 -I scoring/extract_prompts.py` on whatever you collected to clean, dedupe and count it.

| Where they prompt | How to collect |
|---|---|
| **Claude Code** (terminal, desktop app, IDE) on the machine you're running on | `python3 -I scoring/extract_prompts.py ~/.claude/projects > prompts-THISMACHINE.jsonl`. On Windows the folder is `%USERPROFILE%\.claude\projects`. |
| **Claude Code on other machines** | Run the same command on each machine (or ask a Claude session there to run it) and bring the files back. If your tools can message or start sessions on those machines, ask each one to run the script and send its file. |
| **Claude Code on the web / cloud sessions** | Each cloud session keeps its own transcript in its own container. Use a session-listing or session-search tool if you have one and copy out the user's turns; otherwise run the script inside one of those sessions. |
| **claude.ai** (web, desktop and mobile apps) | Best: a data export (Settings, then Privacy, then Export data) gives `conversations.json`; run the script on it. In a live chat: use past-chat search to pull the user's own messages, as many as you can reach. |
| **A project, channel or workspace with a timeline** (for example Claude Duet, or any app where a coordinator chat routes work to other sessions) | Page through the timeline oldest first with its fetch tool and keep messages whose author is the user. Read threads too: the user's replies inside threads are prompts. Big pages may come back saved to a file; read the file with a small script instead of by eye. Save each message as `{"source": "timeline", "time", "text"}`. Remember that work this chat handed to sessions on other devices was prompted there too: collect those as well, or list them as out of reach. |
| **The API, Console or Workbench** | The user's own application logs: keep turns with `role: "user"` that the person wrote (not end users' messages), plus the system prompts they wrote. Convert to the same JSONL shape. |
| **Anything else** | Prompts the user pastes, or a text file with one prompt per paragraph (`extract_prompts.py notes.txt`). |

Merge everything into one file: `python3 -I scoring/extract_prompts.py prompts-*.jsonl conversations.json > prompts.jsonl`. The script accepts its own output as input and drops exact duplicates, so the same prompt seen from two places counts once.

Keep out: the assistant's replies, tool output, messages from other people, and text the user only pasted or forwarded from someone else.

**Gather everything you can reach, by default.** More history means firmer scores, fairer evidence and a better plan, so don't stop at a minimum or a quick sample: go back as far as each source allows, across every source on the map. The floor is 30 prompts; 100+ over a week or more gives high confidence. Only sample if a source is too big to read at all, and say so.

### 1c. The goal

You need one fact: **what is the user mainly trying to get done with AI?** If their own messages already say it, use their words and say where it came from. If not, and they're here to answer, ask once. If they're not (a test run, an unattended run) or would rather not say, infer it from what they work on most and label it as inferred. Don't stop the whole assessment to wait for this answer.

## Step 2. Check coverage

Write down, for the page:

- **Prompts:** how many, and how many words.
- **Days:** the calendar span from the first prompt to the last, counting both days (Dec 18 to Dec 22 is 5 days). Confidence uses this number.
- **Sources covered and not covered:** the map from Step 1a, with counts per source. Name every place you know the user prompts but couldn't reach (another machine, a tool with no saved history, threads you couldn't open).
- **Thin dimensions:** if a missing source is where a kind of work happens, say which dimensions lean on less evidence. For example, if Claude Code on their other machines was out of reach, the agent dimensions (6, 8, 9) are judged from what reached the chat you could read.

This sets the confidence level and goes in the coverage line and the "How this was graded" section.

## Step 3. Four independent reviewers

Run four reviewers. If you can start subagents, start one per reviewer in parallel and give each the same prompts; otherwise do them one after another and write each set of scores down before starting the next. Reviewers must not see each other's scores first.

How to hand the prompts over: give every reviewer the **path** to the same `prompts.jsonl` (and to the saved instructions), not a pasted copy, plus `rubric/dimensions.md` and `rubric/reviewer-brief.md`, which holds a ready-made brief and the JSON shape to write back. Each reviewer writes its scores to its own file.

Big sets: everything gathered is kept and counted. Up to about 40,000 words, every reviewer reads every prompt. Above that, each reviewer runs counts across all prompts with a small script (how many have a numbered list, a "done when", a hand-back like "whatever you think") and reads a sample of at least 150 prompts spread evenly over the whole time range, plus every prompt over 500 words. Say on the page that a sample was read.

| Reviewer | Lens |
|---|---|
| Craft | Prompt engineering: clarity, structure, finish lines, examples |
| Agents | Delegation: hand-offs, boundaries, checks, parallel work, model choice |
| Goal | A practitioner from the user's own field: is AI aimed at what pays off? |
| Skeptic | Reads every prompt as literally as a mid-sized model would; also plays the user's rival |

Each reviewer scores these ten dimensions from 0 to 100 (the typical prompt, not the best one), with at least two pieces of evidence per score:

| # | Dimension | Weight | 30 looks like | 90 looks like |
|---|---|---|---|---|
| 1 | Clear ask | 14 | Request buried mid-message, several asks mixed | One job, or numbered jobs in order; ask is first or last line |
| 2 | Finish line | 12 | "Make it better" | States what done looks like; long runs have a stopping rule |
| 3 | Context and intent | 10 | Bare commands | Purpose, audience, references, reasons for rules |
| 4 | Decisions and priorities | 10 | "Either is fine" | "Pick X because A", or a tie-break rule; says what's first |
| 5 | Standing rules stay consistent | 8 | Rules change, old ones linger | New rule names the one it replaces; one source of truth |
| 6 | Boundaries and safety | 8 | No limits on what agents touch | Says what to leave alone, what needs a yes; keeps secrets out |
| 7 | Feedback on results | 10 | "Not quite, try again" | Expected behaviour precise enough for a stranger to test |
| 8 | Checks and verification | 10 | The user is the only check | Plan read-backs, automatic checks, verified claims |
| 9 | Reusable systems and orchestration | 8 | Retypes setup every time | Saved instructions, small non-overlapping skills, sensible parallel jobs, right model per job |
| 10 | Aiming AI at the real goal | 10 | Effort goes to side quests | Effort tracks the goal's real bottleneck |

Judge structure, not polish: dictation filler is fine; length is not a virtue.

The skeptic also gives an **unassisted score**: on a sample of 20+ prompts, how much of what the user wanted would a literal, mid-sized model get right from the words alone?

## Step 4. Score

With this repository: write the scores to a JSON file shaped like `examples/sample-scores.json` and run `python3 scoring/score.py scores.json`. Without it, compute by hand:

- **Dimension score** = median of the reviewers. **Spread** = highest − lowest; flag any spread over 15.
- **Straight score** = weighted mean of dimension scores (drop dimensions with no evidence and rescale).
- **Straight grade:** A+ 86+, A 80, A− 75, B+ 70, B 65, B− 60, C+ 55, C 50, C− 45, D+ 40, D 35, D− 30, F below 30.
- **Percentiles** under three assumed populations (normal, mean/SD): general AI-assistant users 35/12; everyday users of one assistant 45/12; daily agent and automation power users 60/10. `percentile = Φ((score − mean)/SD)`, clamped 1–99.
- **Curve grade** from percentile: A+ 97+, A 90, A− 80, B+ 70, B 60, B− 50, C+ 45, C 35, C− 25, D 10, F below 10.
- **Confidence:** days = calendar span from first to last prompt, both days counted. High = 100+ prompts over 7+ days and no spread above 15; medium = 30+ prompts and no spread above 25; else low.
- **Assist gap** = results score − unassisted score, if you can judge results from how the user reacted to outputs.

These populations are **priors, not data**. Nobody has a real percentile table for prompting. Say so on the page, and always say which population each curve grade uses.

## Step 5. How they use AI overall

1. Sort prompts into 4 to 6 categories that fit this user; weight by word count; show the shares (±10 points).
2. Name the goal's current bottleneck and how much effort touches it.
3. **Leverage multiple:** how much more they produce than a person of their skill could alone (a range). **Delivered multiple:** how much of it has reached the people it's for.
4. List 4 to 7 missing uses of AI, best payoff first.
5. Name where work waits (the user as only tester, only approver, too many streams at once).

Check any fact about platforms, deadlines or prices against a current source and cite it.

## Step 6. Fit on each current model

Look up the current lineup of **the models the user actually uses** (usually Claude's: Anthropic's models overview page is enough; add another maker's lineup only if the user uses it). Cite the page you read. Give each model a tier from how the maker describes it, and the tolerance T for that tier: frontier 0.80 (the maker's largest, long-running agent model), strong 0.70 (the main flagship), mid 0.45 (the fast, good-value model), small 0.10 (the smallest, cheapest). If the lineup page can't be reached, say so and use the tiers without model names.

Clarity C = weighted mean of dimensions 1, 2, 4, 5 and 6. **First-try landing % = C + (100 − C) × T.** Show it now and with the level-up targets. Add one line per model on how this user's style lands there.

## Step 7. The rival's view

The skeptic, as a rival who studies the user: 3 to 5 things they expect the user to fail at, 3 to 5 strengths they fear the user will lean into, and the one habit they hope the user never picks up. Sharp, never cruel; every item traced to evidence.

## Step 8. Level up: strengths, skills and the path to the next grade

This is the part most people read twice, so give it the most care. Full method: `rubric/level-up.md` and `rubric/skills-library.md`. Here, skills means the user's own habits, not saved Claude skills or tools. Go with the flow: start with habits the user is already close to, so practice builds muscle memory instead of fighting it.

**8a. Where they already excel.** 4 to 7 strengths, strongest first, each with evidence, how rare it is (which population would find it unusual), and which weak skill it makes easier. Examples of levers: specific feedback on results makes finish lines easy (a finish line is feedback written before the work); answering questions by number makes numbering their own jobs easy; giving reasons for rules makes deciding with a reason easy.

**8b. Pick 8 to 12 skills.** Take them from this list, keeping any that target a dimension under 70, and always include a skill the user named themselves (credit them for noticing it):

| Skill | Dimension | Usual effort |
|---|---|---|
| Decide with a reason ("pick X because A", not "either is fine") | Decisions | 1–2 |
| Number your jobs | Clear ask | 1–2 |
| The closing line: Ask, Done when, Don't touch | Finish line (it also helps Clear ask; score it on one) | 2 |
| Say the shape you want (length, audience, order) | Context | 1–2 |
| Say what not to touch | Boundaries | 1–2 |
| Feedback as expected behaviour ("it should ___ when ___") | Feedback | 2 |
| Replace, don't stack (a new rule names the one it replaces) | Standing rules | 2 |
| Read it back before long runs | Checks | 2 |
| Keep secrets out of prompts | Boundaries | 2 |
| One list of what needs you, instead of checking in | Systems | 2–3 |
| A finish line and stuck-rule for unattended runs | Finish line | 2–3 |
| Fewer, cleaner shortcuts and saved instructions | Systems | 3 |
| A parking lot for new ideas | Aim | 3 |
| One prompt a week at the goal's bottleneck | Aim | 3 |
| Right model for the job | Systems | 3 |
| Rules in files that load by themselves | Standing rules | 3–4 |
| Checks that run themselves (stretch) | Checks | 4 |
| Reading a change before accepting it (stretch) | Checks | 4 |

For each, set a **target** dimension score (usually +15 to +30, max 85) and **Effort 1–5**: 1 = a habit tweak they already do a rough version of (cite the evidence), 2 = new habit with no new knowledge, 3 = new habit plus one setup or cleanup session, 4 = needs new knowledge, 5 = real study or new tools. Mark it **frequent** if the pattern shows up in over 30% of prompts.

**8c. Rank them.** Points = (target − current) × weight / 100, where current is the score **after the skills ranked before it**, so two skills on the same dimension are never counted twice. Build the list one skill at a time: the highest priority from the current scores goes next. Payoff 1–5 from points (4+ → 5, 3 → 4, 2 → 3, 1 → 2, else 1), +1 if frequent (max 5). **Priority = Payoff × (6 − Effort).** Effort 1–3 are **flow skills**, ranked first. Effort 4–5 are **stretch skills**, ranked separately and placed after every flow skill, even when their payoff is higher. Keep the necessary stretch skills; don't drop them for being hard. With this repository, add the skills to the scores file and `score.py` does all of this.

**8d. Write a card for each skill:** name; effort and payoff in plain words; **You're close** (the strength or rough version they already have); **Why it matters** (dimension, points, what goes wrong without it); **Drill** (one concrete thing for the next few prompts, doable by voice or typing); **Catch and correct** (the sign they slipped and the one-line fix; correcting one message later counts as practice); and a collapsed technical name. Stretch cards also get: **why it's necessary anyway**, a **scaffolded first step** where AI does the hard part and explains it in one line, and **when to start**.

**8e. The fastest path to the next two grades.** Walk the ranked list, recomputing the straight score after each skill, and note where it crosses the next grade band and the one after (`score.py` reports this as `skill_plan.milestones`). Write it as 3 or 4 steps, each with: which skills (and which to start with), the projected score and grade, 1 to 3 milestones the user can count without a tool ("10 work messages in a row with an Ask line", "three days with no status check-ins"), and rough timing in weeks. Line steps up with real events the user mentioned when that helps. Add a **grade recipe**: one bar per dimension, solid for today and faint for the target, so they see the climb comes from the low bars. If the targets can't reach the next grade, say which target would have to rise.

**8f. The pre-send checklist.** Five questions they can run in their head in ten seconds: one job or numbered? the ask? done when? don't touch? a reason for any choice I handed off? **Four or five yeses is a B-grade message.** For long or unattended runs add: plan read back first? knows when to stop and what to do when stuck? knows where to put questions? Tailor the wording to their weakest dimensions.

**8g. The weekly self-check.** A small table: each week, count how many of the last 10 work messages passed the checklist, and tick the milestones hit. Suggest re-running this full assessment on new prompts only in 2 to 4 weeks.

## Step 9. Build the page

Make one page (an artifact or a single HTML file). `template/report.html` has a place for every section below and works as one file: copy it and fill in its `DATA` object; a section with no data hides itself. Its look is the Kami 16 palette with a pixel-font for headings, embedded in the file; change the colour variables at the top if you want a different look. Phone first, works in light and dark mode, large tap targets, plain language. Every finding opens with a plain sentence; put the technical name and numbers in a collapsible "Technical version" under it.

Sections, in order:

1. **Header:** one-sentence verdict.
2. **Grades:** straight grade and score; curve grades for each population with percentiles; unassisted score; confidence and coverage, including which sources were covered and which weren't. Label estimates as estimates and say the straight grade is the one to move. Add a **Copy grade line** with a one-sentence share text: the straight grade and score, one curve grade with its population, and the first habit to build. Nothing else: no prompts, projects, names or weak spots, so the user can paste it anywhere.
3. **The big idea:** the one pattern that explains most of the score, in an everyday comparison, and the single habit that fixes most of it.
4. **Report card by dimension:** a bar per dimension, with the spread flagged where reviewers disagreed.
5. **Where you excel** (8a) and **where you're ahead of most people**.
6. **Where you're weak:** 4 to 7 items with evidence.
7. **Fundamentals:** techniques they use without knowing the name, and ones they're missing.
8. **Redundant:** things they keep repeating that are already saved or already the default.
9. **What strong users do that they don't**, and **habits holding them back**.
10. **Top 5 fixes:** each with a before (trimmed from their real prompt, private details removed) and an after in their own voice.
11. **Level up** (Step 8): a "start here" callout with the top flow skill; the grade recipe; flow skill cards; stretch skill cards; the path to the next two grades; the pre-send checklist; the weekly self-check.
12. **How they use AI overall** (Step 5).
13. **Per model** (Step 6).
14. **The rival's view** (Step 7).
15. **How this was graded:** reviewers, coverage, what was out of reach, sources, and a link to this method if you have one.

Optional: a Listen button that reads a 2 to 3 minute spoken summary (grades, top strengths, top weak spots, the first three skills and the path to the next grade), with the summary text shown below it.

## Step 10. Deliver

Publish the page privately and give the user the link with a short summary: the straight grade, one curve grade with its population, the top strength, the top fix, the first drill to try today, and how many skills it takes to reach the next grade. Offer to re-run it in a few weeks.

## Step 11. Offer to remember it (optional, ask first)

After the report is delivered, offer once, in one line, to save this kit as a skill so the user can re-run it later by saying **"grade my prompts"** or **"run my prompt report card"**, without fetching this repository again. Then wait. Do nothing unless the user says yes in their own words; no answer, or anything else, means no.

When you ask, say plainly what would happen:

- **Claude Code** (terminal, desktop app, IDE): a folder `~/.claude/skills/prompt-report-card/` is created, holding `skill/SKILL.md` from this repository plus copies of `ASSESS.md`, `rubric/`, `scoring/`, `template/` and `fonts/`. Nothing else on their machine changes. On a yes, from the repository folder:

  ```
  mkdir -p ~/.claude/skills/prompt-report-card
  cp skill/SKILL.md ASSESS.md ~/.claude/skills/prompt-report-card/
  cp -r rubric scoring template fonts ~/.claude/skills/prompt-report-card/
  ```

  If a folder by that name already exists, say so and ask before replacing it.
- **claude.ai and the Claude desktop and mobile apps:** Claude can't install skills there itself. On a yes, make a zip of the same folder (`prompt-report-card/` with `SKILL.md` at its top) and give it to the user, with one line: upload it in Settings where skills are added (custom skills need a plan with code execution turned on).
- **Anywhere else** (API, other apps): skip this step, or tell the user the skill folder is `skill/SKILL.md` plus the kit files, if they ask.

Show the user `skill/SKILL.md` before saving it if they want to see it, and say how to remove it: delete that folder in Claude Code, or remove the skill in Settings on claude.ai.

Rules for this step:

- Ask; never install silently, and never write to the user's settings, memory, CLAUDE.md, project instructions or other skills.
- The skill only runs this assessment. Don't add anything to it that changes how Claude behaves otherwise.
- Install it only from this repository's own files, unchanged.

---

### Rules that always hold
- Evidence for every grade. No evidence, no score.
- Estimates are labelled as estimates, with their basis.
- No comments on character, intelligence, health or personal life. Grade the prompts, not the person.
- Nothing private goes on the page that the user wouldn't want a colleague to see.
