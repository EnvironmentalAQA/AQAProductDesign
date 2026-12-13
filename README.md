# AQA A-level Design and Technology: Product Design (7552) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated — never edit it by hand.

## Rebuild

```
python tools/fetch_aqa.py                # papers, mark schemes, examiners' reports, NEA guidance and reports (Nov 2020 – June 2025, specimens)
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
```

Preview: the `aqadt-site` launch configuration (port 8821).

## What is where

- `bank/topics.py` – 20 sections (3.1.1–3.1.14 for Paper 1, 3.2.1–3.2.10 for Paper 2, and maths skills for both), 36 topics.
- `bank/q_p1.py`, `q_p1ext.py` – Paper 1 questions; 6, 9 and 12-mark answers use `lv(marks, kind)` levels with AO3/AO4 indicative content.
- `bank/q_p2.py` – Paper 2 Section A product-analysis questions (kind `"pa"`, products described in words), Section B questions and
  maths-skills questions (calculations carry `answer=`).
- `bank/notes.py` – notes and quick checks for every topic.
- `tools/past.py` – AQA splitter; reads "[2 x 3 marks]" totals; the 2024 specimen papers print bare question numbers, so they are linked, not split.
- `gen/mocks.py` – Paper 1: 120 marks; Paper 2: Section A product analysis 30 + Section B commercial manufacture 50.
- `nea.html` – the design and make project (100 marks, five sections) with links to AQA's NEA reports.

Real AQA papers, mark schemes and reports are © AQA and linked for private revision; everything else is original.

## Old-specification papers

Questions from the AQA Product Design (3-D Design) 2555 papers (PROD1 and PROD3, to 2017) that still test 7552 content, from the Internet
Archive's copies of AQA's filestore (`bank/legacy_spec.py`).

```
python tools/fetch_legacy.py
python tools/legacy.py --crops --pdfdata
python build.py
```

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
