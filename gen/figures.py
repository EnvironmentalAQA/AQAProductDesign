"""Render graphs once and cache them by content hash: matplotlib -> SVG (site) and PNG (PDF),
drawn black-on-white on graph paper like an AQA paper.  Files: site/fig/<hash>.svg, build/fig/<hash>.png."""
import hashlib, json, os, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator

from .model import C
from . import markup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVG_DIR = os.path.join(ROOT, "site", "fig")
PNG_DIR = os.path.join(ROOT, "build", "fig")
plt.rcParams.update({"font.family": "Arial", "font.size": 10, "axes.linewidth": 0.9, "svg.fonttype": "path", "mathtext.default": "regular"})


def _key(obj):
    return hashlib.md5(json.dumps(obj.__dict__, sort_keys=True, default=str).encode()).hexdigest()[:14]


def _paths(k):
    os.makedirs(SVG_DIR, exist_ok=True)
    os.makedirs(PNG_DIR, exist_ok=True)
    return os.path.join(SVG_DIR, k + ".svg"), os.path.join(PNG_DIR, k + ".png")


def _mt(s):
    """Labels use the site's $...$ maths, which matplotlib mathtext reads directly."""
    return re.sub(r"<[^>]+>", "", s or "")


def _graph_paper(ax):
    ax.xaxis.set_minor_locator(AutoMinorLocator(5))
    ax.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax.grid(which="major", color="#9a9a9a", linewidth=0.6)
    ax.grid(which="minor", color="#d4d4d4", linewidth=0.35)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)


def chart(c: C):
    k = "c" + _key(c)
    svgp, pngp = _paths(k)
    if os.path.exists(svgp) and os.path.exists(pngp):
        return k + ".svg", pngp
    fig, ax = plt.subplots(figsize=c.size)
    _graph_paper(ax)
    marks = ["x", "o", "s", "^"]
    if c.style == "bars":
        labels = [str(p[0]) for p in next(iter(c.series.values()))]
        n = len(c.series)
        w = 0.7 / n
        for i, (lab, pts) in enumerate(c.series.items()):
            xs = [j + (i - (n - 1) / 2) * w for j in range(len(pts))]
            ys = [p[1] for p in pts]
            errs = [p[2] if len(p) > 2 else 0 for p in pts]
            ax.bar(xs, ys, width=w, color=["white", "#bdbdbd", "#6f6f6f"][i % 3], edgecolor="black", hatch=["", "", "///"][i % 3], label=_mt(lab),
                   yerr=errs if any(errs) else None, capsize=4, error_kw={"elinewidth": 0.9})
        ax.set_xticks(range(len(labels)))
        ax.set_xticklabels([_mt(l) for l in labels])
        ax.grid(which="both", axis="x", visible=False)
        ax.xaxis.set_minor_locator(plt.NullLocator())
    elif c.style != "blank":
        for i, (lab, pts) in enumerate(c.series.items()):
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            errs = [p[2] if len(p) > 2 else 0 for p in pts]
            if c.style == "points":
                ax.plot(xs, ys, linestyle="none", marker=marks[i % 4], color="black", markersize=6, markerfacecolor="white" if i else "black", label=_mt(lab))
            elif c.style == "curve" and len(xs) > 3:
                import numpy as np
                from scipy.interpolate import PchipInterpolator
                xx = np.linspace(min(xs), max(xs), 240)
                ax.plot(xx, PchipInterpolator(xs, ys)(xx), color="black", linewidth=1.4, linestyle=["-", "--", ":", "-."][i % 4], label=_mt(lab))
            else:
                ax.plot(xs, ys, color="black", linewidth=1.3, marker=marks[i % 4] if len(xs) < 15 else None, markersize=5,
                        markerfacecolor="white" if i % 2 else "black", linestyle=["-", "--", ":", "-."][i % 4], label=_mt(lab))
            if any(errs):
                ax.errorbar(xs, ys, yerr=errs, fmt="none", ecolor="black", elinewidth=0.9, capsize=4)
    if c.logy:
        ax.set_yscale("log")
    if c.xlim:
        ax.set_xlim(*c.xlim)
    if c.ylim:
        ax.set_ylim(*c.ylim)
    ax.set_xlabel(_mt(c.x_label))
    ax.set_ylabel(_mt(c.y_label))
    if len(c.series) > 1 and c.style != "blank":
        ax.legend(frameon=True, fancybox=False, edgecolor="black", fontsize=9)
    fig.savefig(svgp, format="svg", bbox_inches="tight", facecolor="white")
    fig.savefig(pngp, format="png", dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return k + ".svg", pngp


def render(f):
    svg, png = chart(f)
    return {"svg": svg, "png": png, "w": int(f.size[0] * 96), "h": int(f.size[1] * 96)}
