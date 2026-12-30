"""Parse every AQA 7552 (D&T: Product Design) question paper and mark scheme in official-papers/.

AQA numbers parts "0 1 . 1" (question 01, part 1) with "[n marks]" at the right margin.
A whole question (all its parts, with the stem and figures) is one item: it is cropped
from the question paper as one image, its mark-scheme rows are cropped as another,
and the text of every part is kept for topic sorting and search.

Totals are checked against the printed marks: 96 for Papers 1 and 2; Paper 3 prints Section A (24) and all three
topics of Sections B, C and D (9 x 24), so 240.  Every question records the section heading ("Section B Memory") and,
on Paper 3, the option topic ("Topic: Relationships") it sits under.

    python tools/past.py            -> data/past.json  (+ a per-paper check)
    python tools/past.py --crops    -> also renders past/img/*.png
"""
import io, json, os, re, sys
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen import printimg
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "official-papers")
OUT_JSON = os.path.join(ROOT, "data", "past.json")
IMG = os.path.join(ROOT, "past", "img")
PDFDATA = os.path.join(ROOT, "past", "pdfdata")
TOTALS = {"1": 120, "2": 80}
SERIES_ORDER = ["SPEC", "SPEC2", "JUN17", "JUN18", "JUN19", "NOV20", "NOV21", "JUN22", "JUN23", "JUN24", "JUN25"]
X0, X1 = 44, 536          # content column (the right margin holds "do not write" boxes)


def series_label(s):
    if s == "SPEC":
        return "Specimen paper"
    if s == "SPEC2":
        return "Specimen paper (set 2)"
    return {"JUN": "June", "NOV": "November"}[s[:3]] + " 20" + s[3:]


def lines_of(page):
    """Text lines (spans merged by baseline) as dicts sorted top to bottom."""
    rows = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                t = s["text"]
                if not t.strip():
                    continue
                x0, y0, x1, y1 = s["bbox"]
                rows.append({"t": t, "x": x0, "y": y0, "x1": x1, "y1": y1, "bold": bool(s["flags"] & 16) or "Bold" in s["font"]})
    rows.sort(key=lambda r: (r["y"], r["x"]))
    groups = []
    for r in rows:     # cluster spans into baselines, then order each line left to right
        if groups and abs(groups[-1][0]["y"] - r["y"]) < 3.5:
            groups[-1].append(r)
        else:
            groups.append([r])
    out = []
    for g in groups:
        g.sort(key=lambda r: r["x"])
        for r in g:
            if out and out[-1]["gid"] == id(g) and r["x"] >= out[-1]["x1"] - 2 and r["x"] - out[-1]["x1"] < 60:
                o = out[-1]
                o["t"] += ("" if o["t"].endswith(" ") else " ") + r["t"]
                o["x1"] = max(o["x1"], r["x1"])
                o["spans"].append(r)
            else:
                out.append({**r, "spans": [r], "gid": id(g)})
    for o in out:
        o["t"] = re.sub(r"\s+", " ", o["t"]).strip()
    return out


LAB = re.compile(r"^(\d)\s*(\d)(?:\s*\.\s*(\d{1,2}))?(?=\s|$)")
LAB_SPEC = re.compile(r"^(\d{1,2})$")
MARKS = re.compile(r"\[\s*(?:(\d)\s*[x×]\s*)?(\d{1,2})\s+marks?\s*\]")   # "[6 marks]" or "[2 x 3 marks]"


def mval(m):
    return int(m.group(1) or 1) * int(m.group(2))


def content_bottom(page, ls):
    H = page.rect.height
    ys = [l["y"] for l in ls if l["y"] > H - 110 and (re.search(r"Turn over|IB/|\*\d\d\*|^\d{1,2}$|Copyright", l["t"]) or l["x"] < 110 and l["y"] > H - 60)]
    return min(ys) - 4 if ys else H - 55


def parse_qp(path, paper):
    doc = pymupdf.open(path)
    labels = []           # (page, y, q, part or None)
    heads = []            # (page, y, kind, text): "Section B Memory", "Topic: Relationships"
    marks = []            # (page, y, n)
    texts = []            # (page, y, x, text)
    end = None
    q = 0
    boxed = any(re.match(r"^0\s*1(?=\s|$)", l["t"]) for page in list(doc)[1:3] for l in lines_of(page))   # numbers printed "0 1", so a lone "5" is part of a figure
    for pn, page in enumerate(doc):
        if pn == 0:
            continue
        ls = lines_of(page)
        full = " ".join(l["t"] for l in ls)
        bottom = content_bottom(page, ls)
        for l in ls:
            if l["y"] < 40 or l["y"] > bottom + 2:
                continue
            if re.search(r"END\s+OF\s+QUESTIONS", l["t"]):
                end = (pn, l["y"])
                break
            mt = re.match(r"^Topic\s*:\s*(.+)$", l["t"])
            if mt:
                heads.append((pn, l["y"], "topic", mt.group(1).strip()))
                continue
            msx = re.match(r"^Section\s+([A-D])\b\s*(.*)$", l["t"])
            if msx and l["spans"][0]["bold"]:
                nxt = [o for o in ls if 0 < o["y"] - l["y"] < 40 and o["spans"][0]["bold"] and not o["t"].startswith("Answer")]
                name = msx.group(2) or (nxt[0]["t"] if nxt else "")
                heads.append((pn, l["y"], "section", f"{msx.group(1)} {name}".strip()))
                continue
            if l["x"] < 96 and l["spans"][0]["bold"]:
                m = LAB.match(l["t"])
                mq = mp = None
                if m:
                    mq, mp = int(m.group(1) + m.group(2)), m.group(3)
                else:
                    m2 = None if boxed else LAB_SPEC.match(l["t"])
                    if m2:
                        mq, mp = int(m2.group(1)), None
                if mq is not None and mq in (q, q + 1) and mq > 0:
                    # "0 7" printed on its own line above ". 2" (JUN17 style) -> look for the part on the next span
                    if mp is None:
                        nxt = [s for s in ls if abs(s["y"] - l["y"]) < 3.5 and s is not l and s["x"] < 110]
                        for s in nxt:
                            mm = re.match(r"^\.\s*(\d{1,2})", s["t"])
                            if mm:
                                mp = mm.group(1)
                    q = mq
                    labels.append((pn, l["y"], q, int(mp) if mp else None))
                    rest = l["t"][m.end():].strip() if m else ""
                    mk = MARKS.search(rest)
                    if mk:              # "[1 mark]" printed on the same line as the label
                        marks.append((pn, l["y"] + 0.5, mval(mk)))
                        rest = MARKS.sub("", rest).strip()
                    if rest:
                        texts.append((pn, l["y"], l["x"], rest))
                    continue
            mm = MARKS.search(l["t"])
            if mm and l["x1"] > 420:
                marks.append((pn, l["y"], mval(mm)))
                pre = MARKS.sub("", l["t"]).strip()
                if pre and l["x"] < X1:
                    texts.append((pn, l["y"], l["x"], pre))
                continue
            if l["x"] < X1 and q:
                texts.append((pn, l["y"], l["x"], l["t"]))
        if end:
            break
    # dedupe labels: JUN17 style prints "0 2" on every page of a question as a running head (x 51, y 66) with no part
    clean = []
    seen = set()
    for lab in labels:
        key = (lab[2], lab[3])
        if lab[3] is None and any(c[2] == lab[2] for c in clean):
            continue              # repeated stem marker
        if key in seen:
            continue
        seen.add(key)
        clean.append(lab)
    labels = clean
    pos = lambda pn, y: pn * 10000 + y
    # assign marks + text to the label in force at that position
    lpos = [pos(l[0], l[1]) for l in labels]

    def owner(pn, y):
        p = pos(pn, y)
        k = None
        for i, lp in enumerate(lpos):
            if lp <= p + 3:
                k = i
        return k

    parts = {}
    for i, (pn, y, qq, pp) in enumerate(labels):
        sec = [h[3] for h in heads if h[2] == "section" and pos(h[0], h[1]) < pos(pn, y)]
        top = [h for h in heads if h[2] == "topic" and pos(h[0], h[1]) < pos(pn, y)]
        sec_y = max([pos(h[0], h[1]) for h in heads if h[2] == "section" and pos(h[0], h[1]) < pos(pn, y)] or [0])
        opt = top[-1][3] if top and pos(top[-1][0], top[-1][1]) > sec_y else None
        parts[i] = {"q": qq, "part": pp, "page": pn, "y": y, "marks": 0, "text": "", "section": sec[-1] if sec else None, "option": opt}
    for pn, y, n in marks:
        k = owner(pn, y)
        if k is not None:
            parts[k]["marks"] += n
    closed = {}
    for pn, y, n in marks:
        k = owner(pn, y)
        if k is not None:
            closed[k] = min(closed.get(k, 1e12), pos(pn, y))
    for pn, y, x, t in texts:
        t = re.sub(r"_{3,}|�{3,}|\.{6,}", " ", t).strip()     # answer lines are not question text
        if not t:
            continue
        k = owner(pn, y)
        if k is None:
            continue
        # text after a part's mark is the intro to the next part - except in Section B, where a multiple-choice
        # question's options are printed after its "[1 mark]"
        mcq = labels[k][3] is None and parts[k]["marks"] == 1 and (k + 1 == len(labels) or labels[k + 1][3] is None)
        if k in closed and pos(pn, y) > closed[k] + 2 and k + 1 < len(labels) and not mcq:
            k += 1          # intro to the next part (or the next question's stem)
        parts[k]["text"] += " " + t
    n_pages = len(doc)
    doc.close()
    return [parts[i] for i in range(len(labels))], end, n_pages


# ----------------------------------------------------------------------------- mark schemes
MSLAB = re.compile(r"^(\d)\s?(\d)(?:\s*\.\s*(\d{1,2}))?(?=\s|$)")     # "0 1", "01", "0 1 . 2"


def hlines(page):
    ys = []
    for d in page.get_drawings():
        for it in d["items"]:
            if it[0] == "l":
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 1.5 and abs(a.x - b.x) > 150:
                    ys.append(a.y)
            elif it[0] == "re":
                r = it[1]
                if r.height < 2.5 and r.width > 150:
                    ys.append(r.y0)
                elif r.width > 150:
                    ys += [r.y0, r.y1]
    return sorted(set(round(y, 1) for y in ys))


def parse_ms(path):
    doc = pymupdf.open(path)
    labels = []          # (page, row_top, q, part)
    started = False
    last = (0, 0)
    for pn, page in enumerate(doc):
        ls = lines_of(page)
        if not started:
            if pn >= 2 and any(MSLAB.match(l["t"]) and l["bold"] for l in ls if l["x"] < 100):
                started = True
            else:
                continue
        hl = hlines(page)
        heads = [l["y"] for l in ls if l["bold"] and re.match(r"^Question\b", l["t"]) and l["x"] < 120]
        for l in ls:
            if l["x"] > 100:
                continue
            m = MSLAB.match(l["t"])
            if not m or not l["bold"]:
                continue
            q, p = int(m.group(1) + m.group(2)), int(m.group(3) or 0)
            if l["y"] > page.rect.height - 60:
                continue
            if not (q == last[0] and p > last[1] or last[0] < q <= last[0] + 4) or q > 60:
                continue
            last = (q, p)
            above = [y for y in hl if y < l["y"] - 1]
            top = above[-1] if above else l["y"] - 6
            hd = [h for h in heads if h < top + 2 and top - h < 45]
            if hd:
                top = hd[-1] - 4
            labels.append((pn, top, q, p))
    n = len(doc)
    doc.close()
    return labels, n


def _keys_text(doc, first):
    """Column layout read as text: a run of consecutive question numbers followed by a run of the same number of
    letters (page headers removed, so a run may continue onto the next page)."""
    lines = []
    for page in doc:
        ls = [l.strip() for l in page.get_text().split("\n")]
        if ls and ls[0].startswith("MARK SCHEME"):
            ls = ls[1:]
            while ls and not ls[0]:
                ls = ls[1:]
            if ls and re.fullmatch(r"\d{1,3}", ls[0]):      # page number
                ls = ls[1:]
        lines += [l for l in ls if l]
    keys, k = {}, 0
    while k < len(lines):
        run = []
        while k < len(lines) and re.fullmatch(r"\d{1,2}", lines[k]) and (not run or int(lines[k]) == run[-1] + 1):
            run.append(int(lines[k]))
            k += 1
        if len(run) >= 3 and run[0] >= first:
            c = 0
            while k + c < len(lines) and re.fullmatch(r"[A-D]", lines[k + c]):
                c += 1
            if c == len(run) + 1 and lines[k] == "A":
                k += 1                                           # an 'A' (answer) column header before the letters
            elif 3 <= c < len(run):
                run = run[len(run) - c:]                         # a stray number (a mark total) ran into the list
            lets = lines[k:k + len(run)]
            if len(lets) == len(run) and all(re.fullmatch(r"[A-D]", x) for x in lets):
                for q, l in zip(run, lets):
                    keys.setdefault(q, l)
                k += len(run)
            continue
        if not run:
            k += 1
    return keys


def parse_keys(path, first_mcq=None):
    """Section B multiple-choice answer key -> {q: 'A'..'D'}.  Older schemes print a row of question numbers above a
    row of letters ('Keys to Objective Test Questions'), sometimes split across a page break; newer ones a table with
    the number in the Question column and the letter beside it in the Key column.  Text runs are read first, then
    word positions fill any gaps on the key pages (and the pages after the first one)."""
    first = first_mcq or 6
    doc = pymupdf.open(path)
    keys = _keys_text(doc, first)
    started = False
    for page in doc:
        t = page.get_text()
        if re.search(r"\bKeys?\b", t):
            started = True
        if not started:
            continue
        words = page.get_text("words")
        nums = [w for w in words if re.fullmatch(r"\d{1,2}", w[4]) and w[1] > 60]
        lets = [w for w in words if re.fullmatch(r"[A-D]", w[4])]
        for n in nums:
            q = int(n[4])
            if q < first or q in keys:
                continue
            cx, cy = (n[0] + n[2]) / 2, (n[1] + n[3]) / 2
            beside = [w for w in lets if abs((w[1] + w[3]) / 2 - cy) < 3.5 and 0 < w[0] - n[2] < 160]
            below = [w for w in lets if abs((w[0] + w[2]) / 2 - cx) < 7 and 4 < w[1] - n[3] < 60]
            cand = sorted(beside, key=lambda w: w[0]) or sorted(below, key=lambda w: w[1])
            if cand:
                keys[q] = cand[0][4]
    doc.close()
    return keys


# ----------------------------------------------------------------------------- crops
def trim_bottom(img, pad=10):
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    last = h - 1
    while last > 0 and not any(px[x, last] < 200 for x in range(0, w, 3)):
        last -= 1
    return img.crop((0, 0, w, min(h, last + pad)))


def squeeze(img, keep=36):
    """Collapse runs of blank rows longer than `keep` px (blank answer/working space)."""
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    blank = [not any(px[x, y] < 215 for x in range(0, w, 2)) for y in range(h)]
    rows, run = [], 0
    for y in range(h):
        run = run + 1 if blank[y] else 0
        if run <= keep:
            rows.append(y)
    if len(rows) == h:
        return img
    out = Image.new(img.mode, (w, len(rows)), 255)
    for i, y in enumerate(rows):
        out.paste(img.crop((0, y, w, y + 1)), (0, i))
    return out


def regions(doc, start, stop, top_default=45, skip_blank=True):
    """start/stop = (page, y); stop None = to the end marker / document end."""
    out = []
    pn0, y0 = start
    pn1, y1 = stop if stop else (min(pn0 + 6, len(doc) - 1), None)
    for pn in range(pn0, pn1 + 1):
        page = doc[pn]
        ls = lines_of(page)
        bottom = content_bottom(page, ls)
        ys = y0 - 6 if pn == pn0 else top_default
        ye = (y1 - 6) if (stop and pn == pn1) else bottom
        for l in ls:   # stop before "Turn over for the next question"
            if ys < l["y"] < ye and re.search(r"Turn over for the next question|There are no questions printed on this page|DO NOT WRITE ON THIS PAGE|ANSWER IN THE SPACES PROVIDED", l["t"], re.I):
                ye = l["y"] - 6 if re.search(r"Turn over for the next", l["t"], re.I) else ye
        txt = page.get_text("text", clip=pymupdf.Rect(X0, ys, X1, ye))
        if skip_blank and (not txt.strip() or re.search(r"There are no questions printed on this page|BLANK PAGE|DO NOT WRITE ON THIS PAGE", txt)):
            continue
        if ye - ys > 12:
            out.append((pn, ys, ye))
    return out


def render(doc, regs, path, x0=X0, x1=X1, zoom=1.5):
    ims = []
    for pn, ys, ye in regs:
        page = doc[pn]
        pix = page.get_pixmap(clip=pymupdf.Rect(x0, ys, x1, min(ye, page.rect.height)), matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csGRAY)
        ims.append(squeeze(trim_bottom(Image.open(io.BytesIO(pix.tobytes("png"))))))
    if not ims:
        return None
    W = max(i.width for i in ims)
    gap = 12
    Ht = sum(i.height for i in ims) + gap * (len(ims) - 1)
    canvas = Image.new("L", (W, Ht), 255)
    y = 0
    for i, im in enumerate(ims):
        canvas.paste(im, (0, y))
        y += im.height
        if i < len(ims) - 1:
            for x in range(0, W, 8):
                for dx in range(4):
                    if x + dx < W:
                        canvas.putpixel((x + dx, y + gap // 2), 185)
            y += gap
    canvas.quantize(colors=16).save(path, optimize=True)
    return list(canvas.size)


# ----------------------------------------------------------------------------- print images (PDF export)
PX0, PX1 = 41, 537


def print_regions_qp(doc, regs, ps):
    out = []
    for pn, ys, ye in regs:
        page = doc[pn]
        here = [(p["y"], p["part"]) for p in ps if p["page"] == pn and ys - 2 <= p["y"] < ye]
        labels = printimg.box_labels(page, here)
        blanks = [(l["x"] - 2, l["y"] - 1, l["x1"] + 2, l["y1"] + 1) for l in lines_of(page)
                  if ys < l["y"] < ye and re.search(r"Question \d+ continues on the next page", l["t"])]
        out.append(printimg.region(page, PX0, PX1, ys, ye, labels, blanks))
    return out


def print_regions_ms(doc, regs, qn):
    out = []
    for pn, ys, ye in regs:
        page = doc[pn]
        lines = lines_of(page)
        head = [l["y1"] for l in lines if "MARK SCHEME" in l["t"] and l["y"] < 60]
        if head and ys < head[0] + 14:
            ys = head[0] + 14
        if ye - ys < 8:
            continue
        labels = []
        for l in lines:
            sp = l["spans"][0]
            m = MSLAB.match(sp["t"].strip())
            if l["x"] < 100 and ys <= l["y"] < ye and m and int(m.group(1) + m.group(2)) == qn and len(sp["t"].strip()) <= 8:
                labels.append((sp["x"], sp["y"], sp["x1"] - sp["x"], sp["y1"] - sp["y"], "txt", int(m.group(3)) if m.group(3) else None))
        out.append(printimg.region(page, 30, page.rect.width - 25, ys, ye, labels))
    return out


# ----------------------------------------------------------------------------- main
def files():
    out = {}
    for n in os.listdir(SRC):
        m = re.match(r"AQA-7552-(1|2)-(QP|MS|ER)-([A-Z0-9]+)\.pdf$", n)
        if m and m.group(3) != "SPEC":      # the 2024 specimen papers print bare question numbers; they are linked, not split
            out.setdefault((m.group(1), m.group(3)), {})[m.group(2)] = n
    return out


def main():
    crops = "--crops" in sys.argv
    pdfdata = "--pdfdata" in sys.argv
    os.makedirs(PDFDATA, exist_ok=True)
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    os.makedirs(IMG, exist_ok=True)
    allp, ok = [], True
    for (paper, series), fs in sorted(files().items(), key=lambda kv: (kv[0][0], SERIES_ORDER.index(kv[0][1]))):
        if "QP" not in fs or (only and f"{paper}-{series}" not in only):
            continue
        qp_path = os.path.join(SRC, fs["QP"])
        parts, end, npg = parse_qp(qp_path, paper)
        if False:
            per_q = {}
            for p in parts:
                per_q.setdefault(p["q"], []).append(p)
            for qn, ps in per_q.items():
                if len(ps) == 1 and ps[0]["part"] is None and ps[0]["marks"] == 0 and \
                        sum(x["marks"] for x in per_q.get(qn - 1, [])) == 1:
                    ps[0]["marks"] = 1
        qnums = sorted({p["q"] for p in parts})
        essay_q = None
        total = 0
        for qn in qnums:
            ps = [p for p in parts if p["q"] == qn]
            ess = [p for p in ps if p["marks"] == 25]
            if False:
                essay_q = qn
                total += 25 + sum(p["marks"] for p in ps if p["marks"] != 25)
            else:
                total += sum(p["marks"] for p in ps)
        flag = "OK" if total == TOTALS[paper] else "!!"
        ok &= flag == "OK"
        msl, msn = ([], 0)
        keys = {}
        if "MS" in fs:
            msl, msn = parse_ms(os.path.join(SRC, fs["MS"]))
            keys = {}
            msl = [m for m in msl if m[2] not in keys]
        ms_q = sorted({m[2] for m in msl} | set(keys))
        print(f"{flag} 7552/{paper} {series:5s} questions={len(qnums):2d} parts={len(parts):3d} marks={total:3d}/{TOTALS[paper]}  "
              f"ms_parts={len(msl)} ms_questions={len(ms_q)}{'' if ms_q == qnums else '  MS MISMATCH ' + str(ms_q)}")
        rec = {"paper": paper, "series": series, "label": series_label(series), "qp": fs["QP"], "ms": fs.get("MS"), "er": fs.get("ER"),
               "total": total, "items": []}
        doc = pymupdf.open(qp_path)
        msdoc = pymupdf.open(os.path.join(SRC, fs["MS"])) if fs.get("MS") else None
        for i, qn in enumerate(qnums):
            ps = [p for p in parts if p["q"] == qn]
            first = ps[0]
            nxt = next((p for p in parts if p["q"] == qnums[i + 1]), None) if i + 1 < len(qnums) else None
            stop = (nxt["page"], nxt["y"]) if nxt else (end if end else None)
            regs = regions(doc, (first["page"], first["y"]), stop)
            stem = " ".join(p["text"] for p in ps if p["part"] is None).strip()
            subs = [{"part": p["part"], "marks": p["marks"], "text": re.sub(r"\s+", " ", p["text"]).strip()} for p in ps if p["part"] is not None]
            if not subs:    # single-part question
                subs = [{"part": None, "marks": sum(p["marks"] for p in ps), "text": re.sub(r"\s+", " ", stem)}]
                stem = ""
            mk = sum(s["marks"] for s in subs if not (qn == essay_q and s["marks"] == 25)) + (25 if qn == essay_q else 0)
            item = {"id": f"{paper}-{series}-{qn:02d}", "q": qn, "marks": mk, "essay": qn == essay_q, "stem": re.sub(r"\s+", " ", stem),
                    "section": first["section"], "option": first["option"],
                    "subs": subs, "page": regs[0][0] + 1 if regs else first["page"] + 1, "pages": sorted({r[0] + 1 for r in regs})}
            if crops and regs:
                item["img"] = f"{item['id']}.png"
                item["size"] = render(doc, regs, os.path.join(IMG, item["img"]))
            if qn in keys:
                item["key"] = keys[qn]
            pq, pms = [], []
            if pdfdata and regs and qn != essay_q:
                pq = print_regions_qp(doc, regs, ps)
            if msdoc is not None:
                mine = [m for m in msl if m[2] == qn]
                later = [m for m in msl if m[2] > qn]
                if mine:
                    item["ms_page"] = mine[0][0] + 1
                    if crops or pdfdata:
                        st = (mine[0][0], mine[0][1] + 6)
                        sp = (later[0][0], later[0][1] + 6) if later else None
                        mregs = regions(msdoc, st, sp, top_default=40, skip_blank=False)
                        if not later:   # last question: stop at the end of the table on its last page
                            mregs = mregs[:4]
                        if crops:
                            item["ms_img"] = f"{item['id']}-ms.png"
                            item["ms_size"] = render(msdoc, mregs, os.path.join(IMG, item["ms_img"]), x0=30, x1=msdoc[0].rect.width - 25, zoom=1.3)
                        if pdfdata and qn != essay_q:
                            pms = print_regions_ms(msdoc, mregs, qn)
            if pq:
                with open(os.path.join(PDFDATA, item["id"] + ".json"), "w") as f:
                    json.dump({"q": pq, "ms": pms}, f, separators=(",", ":"))
            rec["items"].append(item)
        doc.close()
        if msdoc:
            msdoc.close()
        allp.append(rec)
    if only and os.path.exists(OUT_JSON):
        old = [r for r in json.load(open(OUT_JSON, encoding="utf-8")) if f"{r['paper']}-{r['series']}" not in only]
        allp = sorted(old + allp, key=lambda r: (r["paper"], SERIES_ORDER.index(r["series"])))
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(allp, f, indent=1, ensure_ascii=False)
    print("all totals OK" if ok else "SOME TOTALS WRONG")


if __name__ == "__main__":
    main()
