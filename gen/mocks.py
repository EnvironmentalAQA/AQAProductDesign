"""Assemble mock papers to the 7552 structure.

  Paper 1 (120 marks, 2 hours 30 minutes): technical principles (3.1) and maths, short answers first, extended answers later.
  Paper 2 (80 marks, 1 hour 30 minutes): Section A product analysis (30 marks, questions of kind "pa" on a product described
          in the paper); Section B commercial manufacture (50 marks) on 3.2 and maths.

Every section is filled with exactly its marks (randomised subset-sum over question units, least-used first), so every
set adds up and is reproducible."""
import random
from collections import Counter
from bank.topics import BY_SLUG, PAPERS, SECTIONS

SEC = {s["n"]: s for s in SECTIONS}


def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    return sec(q) in PAPERS[paper]["sections"]


def pick(pool, target, kmin, kmax, rng, used, tries=500, maxrep=1, order=True):
    """Randomised exact subset-sum (least-used first), keeping only sets that meet the count and repeat rules."""
    best = None
    for _ in range(tries):
        cands = pool[:]
        rng.shuffle(cands)
        cands.sort(key=lambda q: used[q.id] + rng.random() * 1.5)
        par = [-1] * (target + 1)
        par[0] = -2
        for i, q in enumerate(cands):
            for s in range(target, q.marks - 1, -1):
                if par[s] == -1 and par[s - q.marks] != -1:
                    par[s] = i
        if par[target] == -1:
            return []
        sel, s = [], target
        while s > 0:
            q = cands[par[s]]
            sel.append(q)
            s -= q.marks
        reps = Counter(q.topic for q in sel)
        if not kmin <= len(sel) <= kmax or max(reps.values()) > maxrep:
            continue
        score = sum(used[q.id] for q in sel)
        if best is None or score < best[0]:
            best = (score, sel)
        if best[0] == min(used[q.id] for q in pool) * len(sel):
            break
    if not best:
        return []
    if not order:
        return best[1]
    return sorted(best[1], key=lambda q: (max(p.marks for p in q.parts), q.marks, q.id))


def fill(pool, target, rng, used, kmin=2, kmax=None, order=True):
    kmax = kmax or (9 if target <= 24 else 16 if target <= 50 else 30)
    for rep in (1, 2, 3, 4, 6, 99):
        sel = pick(pool, target, kmin, kmax, rng, used, maxrep=rep, order=order)
        if sel:
            return sel
    return []


def units(questions):
    """Self-contained parts of a theory question can be picked on their own; a question with an introduction (shared
    context or a product) stays whole, and so do product-analysis questions."""
    from dataclasses import replace
    out = []
    for q in questions:
        if q.kind or q.intro or len(q.parts) == 1:
            out.append(q)
        else:
            out += [replace(q, id=f"{q.id}.{k}", parts=[p], figs=q.figs if k == 1 else []) for k, p in enumerate(q.parts, 1)]
    return out


def skeleton_ids(questions):
    return sorted({q.group for q in questions if q.kind in ("skelc", "skeld") and q.group})


def assemble(paper, n, questions, used, option=None, seed=0):
    rng = random.Random(1000 * paper + n + seed)
    qs, sections, ok = [], [], True
    allu = units(questions)
    skel = None
    if paper == 1:
        layout = [("", [q for q in allu if eligible(q, 1) and not q.kind], 120, 14, 40)]
    else:
        layout = [("Section A – Product analysis", [q for q in allu if q.kind == "pa"], 30, 2, 6),
                  ("Section B – Commercial manufacture", [q for q in allu if eligible(q, 2) and not q.kind], 50, 5, 16)]
    for head, pool, marks, kmin, kmax in layout:
        sel = fill(pool, marks, rng, used, kmin, kmax, order=True)
        if not sel:
            ok = False
        if head:
            sections.append((head, len(qs)))
        qs += sel
    for x in qs:
        used[x.id] += 1
    printed = sum(q.marks for q in qs)
    tot = printed or 1
    d = round(sum(q.d * q.marks for q in qs) / tot)
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "questions": qs, "mcqs": [], "essays": [], "skeleton": skel,
            "marks": PAPERS[paper]["marks"] if ok and printed == PAPERS[paper]["marks"] else 0, "printed": printed, "sections": sections,
            "option": None, "d": max(1, min(5, d)), "topics": topics, "ok": ok}
