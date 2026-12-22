#!/usr/bin/env python3
"""Score a prompting assessment.

Usage:
    python3 scoring/score.py path/to/scores.json [--weights scoring/weights.json]

Reads reviewer scores (0-100 per dimension), combines them, and prints a JSON
result: per-dimension medians and spread, the straight score and grade,
estimated percentiles and curve grades for each population, a confidence
level, the assist gap, per-model fit, and a level-up projection, and (when "skills" are given) a ranked skill plan
with the cheapest path to the next two grades (or to "goal_grades").

Only the standard library is used. See rubric/scoring.md for the math.
"""
import json
import math
import statistics
import sys
from pathlib import Path


def band(score, bands):
    for floor, letter in bands:
        if score >= floor:
            return letter
    return bands[-1][1]


def normal_cdf(x, mean, sd):
    return 0.5 * (1 + math.erf((x - mean) / (sd * math.sqrt(2))))


def weighted(scores, dims):
    total = sum(d["weight"] for k, d in dims.items() if k in scores)
    if total == 0:
        raise ValueError("no scored dimensions")
    return sum(scores[k] * d["weight"] for k, d in dims.items() if k in scores) / total


def payoff_rating(points):
    for floor, rating in ((4, 5), (3, 4), (2, 3), (1, 2)):
        if points >= floor:
            return rating
    return 1


def skill_plan(skills, scores, dims, cfg, goal_grades=None):
    """Rank skills and find the path to the next two grades.

    Each skill: {"name", "dimension", "target", "effort"} (one dimension each;
    a skill that helps two dimensions is scored on the one it helps most).
    effort 1-5: 1 = a habit tweak the user is close to, 5 = real study.
    gain  = overall points the skill adds from where the score stands when
            it is reached in the plan, so two skills on the same dimension
            are never counted twice
    payoff = 1-5 from gain (4+ pts = 5, 3 = 4, 2 = 3, 1 = 2, less = 1),
             plus 1 (max 5) if the skill has "frequent": true
    priority = payoff x (6 - effort)   (high payoff, low effort first)
    The plan is built greedily: at each step the remaining skill with the
    highest priority (from the current scores) goes next. Skills with effort
    4-5 are "stretch": they only enter after every flow skill, so practice
    starts with the flow. "points_alone" is what the skill would add on its
    own from today's scores.
    """
    pool = [sk for sk in skills if sk["dimension"] in scores]
    current = dict(scores)
    start = weighted(current, dims)
    start_grade = band(start, cfg["grade_bands"])
    floors = sorted({f for f, _ in cfg["grade_bands"] if f > start})
    milestones = floors[:2]
    if goal_grades:
        by_letter = {letter: f for f, letter in cfg["grade_bands"]}
        milestones = sorted(by_letter[g] for g in goal_grades if g in by_letter and by_letter[g] > start) or milestones

    def rate(sk, cur):
        k = sk["dimension"]
        gain = max(0.0, (sk["target"] - cur[k]) * dims[k]["weight"] / 100)
        pay = min(5, payoff_rating(gain) + (1 if sk.get("frequent") else 0))
        if gain == 0:
            pay = 1
        return gain, pay, pay * (6 - sk["effort"])

    flow, stretch, path, reached = [], [], [], {}
    for kind, group in (("flow", [s for s in pool if s["effort"] <= 3]), ("stretch", [s for s in pool if s["effort"] >= 4])):
        left = list(group)
        while left:
            rated = [(sk, *rate(sk, current)) for sk in left]
            rated.sort(key=lambda r: (-r[3], r[0]["effort"], -r[1]))
            sk, gain, pay, prio = rated[0]
            left.remove(sk)
            k = sk["dimension"]
            alone = max(0.0, (sk["target"] - scores[k]) * dims[k]["weight"] / 100)
            row = {
                "name": sk["name"],
                "dimension": dims[k]["name"],
                "effort": sk["effort"],
                "payoff": pay,
                "priority": prio,
                "points": round(gain, 1),
                "points_alone": round(alone, 1),
                "kind": kind,
            }
            if gain == 0:
                row["note"] = "adds nothing to the score once the skills before it are reached; keep it only if it helps in other ways"
            (flow if kind == "flow" else stretch).append(row)
            current[k] = max(current[k], sk["target"])
            sc = round(weighted(current, dims), 1)
            g = band(sc, cfg["grade_bands"])
            path.append({"skill": sk["name"], "score_after": sc, "grade_after": g})
            for m in milestones:
                if sc >= m and m not in reached:
                    reached[m] = {"grade": band(m, cfg["grade_bands"]), "score": m, "after_skill": sk["name"], "skills_needed": len(path)}
    return {
        "start": {"score": round(start, 1), "grade": start_grade},
        "flow_skills": flow,
        "stretch_skills": stretch,
        "path": path,
        "milestones": [reached.get(m, {"grade": band(m, cfg["grade_bands"]), "score": m, "after_skill": None, "note": "not reached with these targets; raise targets or add skills"}) for m in milestones],
    }


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    data = json.loads(Path(argv[1]).read_text())
    wpath = Path(argv[argv.index("--weights") + 1]) if "--weights" in argv else Path(__file__).with_name("weights.json")
    cfg = json.loads(wpath.read_text())
    dims = cfg["dimensions"]

    # 1. Combine reviewers: median per dimension, spread = max - min.
    per_dim = {}
    for key in dims:
        vals = [r[key] for r in data["reviewers"].values() if key in r]
        if not vals:
            continue
        per_dim[key] = {
            "name": dims[key]["name"],
            "score": round(statistics.median(vals), 1),
            "spread": max(vals) - min(vals),
            "reviewers": len(vals),
        }
    scores = {k: v["score"] for k, v in per_dim.items()}

    # 2. Straight score and grade.
    straight = round(weighted(scores, dims), 1)
    result = {
        "dimensions": per_dim,
        "straight": {"score": straight, "grade": band(straight, cfg["grade_bands"])},
    }

    # 3. Curve: percentile under each population prior.
    curve = {}
    for key, pop in cfg["populations"].items():
        if key.startswith("_"):
            continue
        pct = round(100 * normal_cdf(straight, pop["mean"], pop["sd"]))
        pct = max(1, min(99, pct))
        curve[key] = {"label": pop["label"], "percentile": pct, "grade": band(pct, cfg["curve_bands"])}
    result["curve"] = curve

    # 4. Confidence from evidence and reviewer agreement.
    ev = data.get("evidence", {})
    n, days = ev.get("prompts", 0), ev.get("days", 0)
    max_spread = max((v["spread"] for v in per_dim.values()), default=0)
    if n >= 100 and days >= 7 and max_spread <= 15:
        conf = "high"
    elif n >= 30 and max_spread <= 25:
        conf = "medium"
    else:
        conf = "low"
    result["confidence"] = {"level": conf, "prompts": n, "days": days, "max_reviewer_spread": max_spread}

    # 5. Assist gap: how much the model is doing the user's job.
    if "unassisted" in data:
        u = data["unassisted"]
        result["unassisted"] = {"score": u, "grade": band(u, cfg["grade_bands"])}
        if "results" in data:
            result["assist_gap"] = round(data["results"] - u, 1)

    # 6. Model fit: landing = C + (100 - C) * T, C = clarity score.
    clarity_keys = [k for k in cfg["clarity_dimensions"] if k in scores]
    C = weighted({k: scores[k] for k in clarity_keys}, {k: dims[k] for k in clarity_keys})
    targets = data.get("targets", {})
    C_next = None
    if targets:
        nxt = {k: max(scores[k], targets.get(k, scores[k])) for k in clarity_keys}
        C_next = weighted(nxt, {k: dims[k] for k in clarity_keys})
    fit = {}
    for model, tier in data.get("models", {}).items():
        T = cfg["model_tiers"][tier]
        row = {"tier": tier, "now": round(C + (100 - C) * T)}
        if C_next is not None:
            row["with_targets"] = round(C_next + (100 - C_next) * T)
        fit[model] = row
    result["clarity"] = round(C, 1)
    if fit:
        result["model_fit"] = fit

    # 7. Level-up projection: score if every target is reached.
    if targets:
        projected = {k: max(scores[k], targets.get(k, scores[k])) for k in scores}
        p = round(weighted(projected, dims), 1)
        gains = sorted(
            ((dims[k]["name"], round((projected[k] - scores[k]) * dims[k]["weight"] / 100, 1)) for k in scores if projected[k] > scores[k]),
            key=lambda x: -x[1],
        )
        result["level_up"] = {"projected_score": p, "projected_grade": band(p, cfg["grade_bands"]), "points_by_dimension": gains}

    # 8. Skill plan: rank skills by payoff and effort, then walk the cheapest
    #    path through the grade bands.
    if data.get("skills"):
        result["skill_plan"] = skill_plan(data["skills"], scores, dims, cfg, data.get("goal_grades"))

    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
