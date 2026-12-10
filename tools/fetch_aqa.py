"""Download every public AQA A-level Design and Technology: Product Design (7552) question paper, mark scheme,
examiners' report, the specimen papers, the NEA guidance and the specification into official-papers/.

    AQA-7552-{1|2}-{QP|MS|ER}-{NOV20..JUN25|SPEC}.pdf, AQA-7552-SPEC.pdf, AQA-7552-NEA.pdf, AQA-7552-NEA-ER-{SERIES}.pdf

Usage: python tools/fetch_aqa.py    (re-runnable: skips files already present)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = "https://www.aqa.org.uk/subjects/design-and-technology/a-level/design-and-technology-product-design-7552/assessment-resources"
EXTRA = {"AQA-7552-SPEC.pdf": "https://filestore.aqa.org.uk/resources/design-and-technology/specifications/AQA-7552-SP-2017.PDF"}
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}
KIND = {"QP": "QP", "MS": "MS", "W-MS": "MS", "WRE": "ER", "INS": "INS", "SQP": "QP", "SMS": "MS"}
OTHER = {"AQA-7552-NG-NEA.PDF": "AQA-7552-NEA.pdf", "AQA-75522-EX.PDF": "AQA-7552-2-EX.pdf"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def clean_name(orig):
    o = orig.upper()
    if o in OTHER:
        return OTHER[o]
    if "MQP" in o:
        return None
    m = re.match(r"AQA-7552C[E]?-WRE-((?:JUN|NOV)\d\d)\.PDF$", o)
    if m:
        return f"AQA-7552-NEA-ER-{m.group(1)}.pdf"
    m = re.match(r"AQA-7552([12])-(SQP|SMS)(-2024)?\.PDF$", o)
    if m:
        return f"AQA-7552-{m.group(1)}-{KIND[m.group(2)]}-SPEC.pdf"
    m = re.match(r"AQA-7552([12])-(QP|MS|W-MS|WRE|INS)-((?:JUN|NOV)\d\d)(-CR)?\.PDF$", o)
    if m:
        return f"AQA-7552-{m.group(1)}-{KIND[m.group(2)]}-{m.group(3)}.pdf"
    return None


def main():
    os.makedirs(OUT, exist_ok=True)
    html = get(PAGE).decode("utf-8", "replace").replace('\\"', '"')
    rows = {}
    for m in re.finditer(r'"originalFilename":"([^"]+)".{0,600}?"url":"(https://cdn\.sanity\.io/files/[^"]+)"', html):
        name = clean_name(m.group(1))
        if name and name not in rows:
            rows[name] = {"name": name, "orig": m.group(1), "url": m.group(2)}
    for name, url in EXTRA.items():
        rows[name] = {"name": name, "orig": url.rsplit("/", 1)[1], "url": url}
    for r in sorted(rows.values(), key=lambda r: r["name"]):
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 5000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["orig"], e)
            continue
        if not (data.startswith(b"%PDF") or data.startswith(b"PK")):
            print("  ! not a PDF/zip:", r["orig"])
            continue
        with open(path, "wb") as f:
            f.write(data)
        print(f"  {r['name']:36s} {len(data) // 1024:6d} KB  <- {r['orig']}")
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(sorted(rows.values(), key=lambda r: r["name"]), f, indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
