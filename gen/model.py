"""Data model for the AQA A-level D&T: Product Design (7552) question bank.

Program code: ```python ... ``` blocks and `inline` code (gen/markup.py).

Text markup (gen/markup.py): <b>, <i>, <br>; maths (research methods) in $...$ (LaTeX that both KaTeX and
matplotlib mathtext accept).

Extended answers (6 marks or more, and every 'Discuss' / 'Outline and evaluate' question) are marked by levels, as
AQA does: give the level descriptors with `lv(marks, kind)` (or write "Level n (a–b): ..." lines yourself), then the
indicative content as lines starting "AO1:", "AO2:" or "AO3:".  Short answers use one marking point per mark.

Difficulty d: 1 Foundation (E-D) · 2 Core (C) · 3 Standard (B) · 4 Hard (A) · 5 Stretch (A*).

Mark schemes (P.ms) follow AQA's layout: one marking point per mark (✓); more points than marks means "max n".
Lines beginning "Accept", "Reject", "Ignore", "Note", "Allow", "Condone", "Do not accept" or "ECF" go in the
Comments column and earn nothing themselves.  For a calculation give `answer` (the final value with unit);
the first marking point then restates it.
"""
from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Union
import re

LEVEL = re.compile(r"^Level\s+(\d)\s*\((\d+)\s*[–-]\s*(\d+)\)\s*:\s*")
CONTENT = re.compile(r"^AO([1-4])\s*:\s*")

_LV_TEXT = {
    "discuss": [
        "A detailed and balanced analysis and evaluation: well-developed points supported by accurate technical knowledge and specific examples of "
        "materials, processes and products, with justified judgements and a clear conclusion. Technical language is used precisely throughout.",
        "A good analysis and evaluation: a range of relevant points, mostly developed, with sound technical knowledge and some examples. Judgements are "
        "made but not always fully justified.",
        "Some relevant points, mostly descriptive or undeveloped, with limited technical knowledge and few specific examples; little evaluation.",
        "A few basic points with little or no technical understanding or evaluation."],
    "describe": [
        "A detailed, accurate and logically sequenced description of every stage, naming specific tools, equipment, materials and processes, with "
        "correct technical terms; sketches, where used, are clear and annotated.",
        "A mostly accurate description of most stages with some specific detail; some steps are missing or out of order.",
        "A limited description of some stages; generic, with inaccuracies.",
        "One or two relevant statements only."],
    "apply": [
        "Knowledge is applied to the product or context throughout: each point is specific, developed and justified with reference to the product's "
        "function, users, materials and manufacture.",
        "Knowledge is applied to the product in most points; some points are generic or lack justification.",
        "Limited application to the product; points are mostly generic.",
        "Very limited or no application to the product."],
}


def lv(marks, kind="discuss"):
    """Level descriptors for an extended answer: 4 levels when the marks divide by 4 (8, 12, 16, 20), otherwise 3 (6, 10), 2 for 4.  Returns
    "Level n (a–b): ..." lines, highest first, ending with the 0-mark line."""
    n = 4 if marks >= 8 and marks % 4 == 0 else 3 if marks >= 6 else 2
    size = marks // n
    out = []
    for i in range(n):
        lo, hi = marks - size * (i + 1) + 1, marks - size * i
        if i == n - 1:
            lo = 1
        txt = _LV_TEXT[kind][{4: [0, 1, 2, 3], 3: [0, 2, 3], 2: [0, 3]}[n][i]]
        out.append(f"Level {n - i} ({max(1, lo)}–{hi}): {txt}")
    out.append("Note: 0 marks – no relevant content.")
    return out


def split_levels(ms):
    """(levels [(n, lo, hi, text)], content [(ao, text)], other lines)"""
    levels, content, other = [], [], []
    for s in ms:
        m = LEVEL.match(s)
        c = CONTENT.match(s)
        if m:
            levels.append((int(m.group(1)), int(m.group(2)), int(m.group(3)), s[m.end():]))
        elif c:
            content.append((int(c.group(1)), s[c.end():]))
        else:
            other.append(s)
    return levels, content, other


@dataclass
class T:
    """Table.  blank=True: a table the candidate completes ('' cells are left blank)."""
    header: List[str]
    rows: List[List[str]]
    caption: str = ""
    blank: bool = False
    widths: Optional[List[float]] = None


@dataclass
class C:
    """Graph on graph paper.  series: {label: [(x, y) or (x, y, error), ...]}.
    style 'line' joins points, 'curve' a smooth curve, 'points' crosses only, 'bars' a bar chart, 'blank' empty axes."""
    x_label: str
    y_label: str
    series: dict
    style: str = "line"
    caption: str = ""
    xlim: Optional[Tuple[float, float]] = None
    ylim: Optional[Tuple[float, float]] = None
    size: Tuple[float, float] = (6.0, 3.8)
    logy: bool = False


Figure = Union[T, C]


@dataclass
class P:
    """One numbered part, printed "0 3 . 2".
    ms      marking points (one mark each); extra points = "max n"
    answer  the correct answer for a calculation ("Correct answer = 2 marks")
    unit    answer line: None = ordinary answer lines; "" = "........"; "m s$^{-1}$" = "...... m s⁻¹"
    ext     extended response (a 6-mark quality-of-written-communication question)
    """
    text: str
    marks: int
    ms: List[str] = field(default_factory=list)
    d: int = 3
    answer: str = ""
    unit: Optional[str] = None
    lines: Optional[int] = None
    figs: List[Figure] = field(default_factory=list)
    after: str = ""
    ext: bool = False
    draw: int = 0


@dataclass
class Q:
    id: str
    topic: str                    # main topic slug (bank/topics.py)
    parts: List[P]
    intro: str = ""
    figs: List[Figure] = field(default_factory=list)
    also: List[str] = field(default_factory=list)
    title: str = ""
    kind: str = ""                # "" structured · "pa" Paper 2 Section A (product analysis)
    group: str = ""               # skeleton program id for "skelc" / "skeld" questions (bank/skeletons.py)

    @property
    def marks(self):
        return sum(p.marks for p in self.parts)

    @property
    def ext_marks(self):
        return sum(p.marks for p in self.parts if p.ext)

    @property
    def passage(self):
        return []

    @property
    def d(self):
        tot = self.marks or 1
        return max(1, min(5, round(sum(p.d * p.marks for p in self.parts) / tot + 0.01)))

    def leaves(self):
        return self.parts


@dataclass
class M:
    """A one-mark multiple-choice question (quick checks, quick-fire and Section B of the mock papers)."""
    id: str
    topic: str
    stem: str
    options: List[str]
    answer: str = "A"
    d: int = 2
    why: str = ""
    figs: List[Figure] = field(default_factory=list)
    marks = 1


@dataclass
class Note:
    """Revision notes for one topic: sections of (heading, [bullet, ...]); keys = key equations/terms;
    mistakes = where marks are lost; examples = worked examples (question, [steps])."""
    topic: str
    sections: List[Tuple[str, List[str]]]
    keys: List[Tuple[str, str]] = field(default_factory=list)
    mistakes: List[str] = field(default_factory=list)
    examples: List[Tuple[str, List[str]]] = field(default_factory=list)
