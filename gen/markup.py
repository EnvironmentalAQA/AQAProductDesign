"""Text markup -> HTML (site), reportlab paragraph markup (PDF) and plain text (search).

Program code: a fenced block ```...``` (optionally ```python / ```sql / ```pseudo / ```text on the opening fence) is a code
listing; `...` is inline code.  Code is taken literally (no maths, no tags): on the site it becomes <pre class="code">
with light syntax colouring, in PDFs monospaced Courier lines with the indentation kept.

Maths sits in $...$ (inline) or $$...$$ (display) and is written in the LaTeX subset KaTeX and matplotlib mathtext
both accept.  On the site it becomes \\( \\) / \\[ \\] for KaTeX auto-render; in PDFs each snippet is rendered to a
PNG by gen/mathtex.py and placed inline.  Outside maths and code the source may use <b>, <i>, <br> and &entities;.
"""
import re, html as _html
from . import mathtex

_CODE = re.compile(r"```([a-z]*)[ \t]*\n?(.*?)```|`([^`\n]+)`", re.S)
_TOK = re.compile(r"(\$\$.+?\$\$|\$.+?\$)", re.S)


def _code_spans(s):
    """(kind, lang, text): kind 'block', 'inline' or 'text'."""
    pos = 0
    for m in _CODE.finditer(s or ""):
        if m.start() > pos:
            yield "text", "", s[pos:m.start()]
        if m.group(3) is not None:
            yield "inline", "", m.group(3)
        else:
            yield "block", m.group(1) or "python", m.group(2).strip("\n").rstrip()
        pos = m.end()
    if pos < len(s or ""):
        yield "text", "", s[pos:]


def _spans(s):
    for tok in _TOK.split(s or ""):
        if not tok:
            continue
        if tok.startswith("$$"):
            yield True, True, tok[2:-2].strip()
        elif tok.startswith("$") and tok.endswith("$") and len(tok) > 1:
            yield True, False, tok[1:-1].strip()
        else:
            yield False, False, tok


def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


PY_KW = ("False|None|True|and|as|assert|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|"
         "nonlocal|not|or|pass|raise|return|try|while|with|yield")
PS_KW = ("SUBROUTINE|ENDSUBROUTINE|FUNCTION|ENDFUNCTION|PROCEDURE|ENDPROCEDURE|IF|THEN|ELSE|ELSEIF|ENDIF|WHILE|ENDWHILE|REPEAT|UNTIL|FOR|TO|STEP|ENDFOR|"
         "RETURN|OUTPUT|INPUT|USERINPUT|AND|OR|NOT|DIV|MOD|TRUE|FALSE|CASE|OF|ENDCASE|CLASS|ENDCLASS|RECORD|ENDRECORD|ARRAY|CONSTANT|DO")
SQL_KW = ("SELECT|FROM|WHERE|AND|OR|NOT|ORDER|BY|GROUP|HAVING|INSERT|INTO|VALUES|UPDATE|SET|DELETE|CREATE|TABLE|PRIMARY|FOREIGN|KEY|REFERENCES|"
          "JOIN|INNER|ON|AS|ASC|DESC|LIKE|IN|BETWEEN|COUNT|SUM|AVG|MIN|MAX|DISTINCT|NULL|VARCHAR|INT|INTEGER|CHAR|DATE|REAL|FLOAT|BOOLEAN|DROP|ALTER|ADD")
_HL = {
    "python": re.compile(r"(?P<c>#[^\n]*)|(?P<s>\"[^\"\n]*\"|'[^'\n]*')|(?P<k>\b(?:" + PY_KW + r")\b)|(?P<n>\b\d+(?:\.\d+)?\b)|(?P<f>\b(?:print|input|len|range|int|str|float|"
                         r"round|list|dict|open|ord|chr|append|pop|self)\b)"),
    "pseudo": re.compile(r"(?P<c>#[^\n]*)|(?P<s>\"[^\"\n]*\"|'[^'\n]*')|(?P<k>\b(?:" + PS_KW + r")\b)|(?P<n>\b\d+(?:\.\d+)?\b)"),
    "sql": re.compile(r"(?P<c>--[^\n]*)|(?P<s>\"[^\"\n]*\"|'[^'\n]*')|(?P<k>\b(?:" + SQL_KW + r")\b)|(?P<n>\b\d+(?:\.\d+)?\b)", re.I),
    "haskell": re.compile(r"(?P<c>--[^\n]*)|(?P<s>\"[^\"\n]*\")|(?P<k>\b(?:let|in|where|if|then|else|case|of|map|filter|fold[lr]?|head|tail)\b)|(?P<n>\b\d+\b)"),
}


def highlight(code, lang):
    rx = _HL.get(lang)
    if not rx:
        return _esc(code)
    out, pos = [], 0
    for m in rx.finditer(code):
        out.append(_esc(code[pos:m.start()]))
        out.append(f'<span class="h{m.lastgroup}">{_esc(m.group(0))}</span>')
        pos = m.end()
    out.append(_esc(code[pos:]))
    return "".join(out)


def _html_text(s):
    out = []
    for is_math, disp, c in _spans(s):
        if is_math:
            c = _esc(c)
            out.append(f'<span class="mjx-d">\\[{c}\\]</span>' if disp else f"\\({c}\\)")
        else:
            out.append(c)
    return "".join(out)


def html(s):
    out = []
    for kind, lang, c in _code_spans(s):
        if kind == "block":
            out.append(f'<pre class="code lang-{lang}"><code>{highlight(c, lang)}</code></pre>')
        elif kind == "inline":
            out.append(f'<code class="ic">{_esc(c)}</code>')
        else:
            out.append(_html_text(c))
    return "".join(out)


SYM_CHARS = "☐✓"
CODE_FONT = "Courier"


def _pdf_code(c, size):
    lines = []
    for ln in c.split("\n"):
        e = _esc(ln.expandtabs(4))
        lead = len(e) - len(e.lstrip(" "))
        e = "&nbsp;" * lead + e[lead:]          # leading indentation kept; long lines may wrap in narrow table cells
        lines.append(e or "&nbsp;")
    return f'<font face="{CODE_FONT}" size="{size - 1.5:.1f}">' + "<br/>".join(lines) + "</font>"


def _pdf_text(s, size):
    out = []
    for is_math, disp, c in _spans(s):
        if is_math:
            if re.fullmatch(r"\^\{?(-?\d)\}?", c):
                out.append(f"<super>{c.strip('^{}')}</super>")
                continue
            png, w, h, d = mathtex.render_math(c, size=size + (1 if disp else 0))
            img = f'<img src="{png}" width="{w:.2f}" height="{h:.2f}" valign="{-d:.2f}"/>'
            out.append(f"<br/>{img}<br/>" if disp else img)
        else:
            out.append(c.replace("<br>", "<br/>"))
    s = "".join(out)
    return re.sub(f"([{SYM_CHARS}])", r'<font name="Sym">\1</font>', s)


def pdf(s, size=11.0):
    out = []
    for kind, lang, c in _code_spans(s):
        if kind == "block":
            out.append("<br/>" + _pdf_code(c, size) + "<br/>")
        elif kind == "inline":
            out.append(f'<font face="{CODE_FONT}">{_esc(c)}</font>')
        else:
            out.append(_pdf_text(c, size))
    s = "".join(out)
    s = re.sub(r"^(<br/>)+", "", s)
    return re.sub(r"(<br/>)+$", "", s)


_CMD = {"\\times": "×", "\\div": "÷", "\\pi": "π", "\\theta": "θ", "\\alpha": "α", "\\beta": "β", "\\mu": "μ", "\\sigma": "σ", "\\rho": "ρ",
        "\\lambda": "λ", "\\leq": "≤", "\\geq": "≥", "\\neq": "≠", "\\infty": "∞", "\\int": "∫", "\\sum": "Σ", "\\sqrt": "√", "\\pm": "±",
        "\\approx": "≈", "\\in": "∈", "\\mathbb{R}": "ℝ", "\\cdot": "·", "\\to": "→", "\\Rightarrow": "⇒", "\\phi": "φ", "\\delta": "δ", "\\omega": "ω",
        "\\cup": "∪", "\\cap": "∩", "\\subseteq": "⊆", "\\subset": "⊂", "\\emptyset": "∅", "\\overline": "", "\\cdot": "·", "\\land": "∧", "\\lor": "∨", "\\neg": "¬"}


def plain(s):
    """Markup -> readable plain text (search index, titles)."""
    out = []
    for kind, lang, c0 in _code_spans(s or ""):
        if kind != "text":
            out.append(" " + c0.replace("<", " < ").replace(">", " > ") + " ")
            continue
        for is_math, disp, c in _spans(c0):
            if is_math:
                for k, v in _CMD.items():
                    c = c.replace(k, v)
                c = re.sub(r"\\frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"(\1)/(\2)", c)
                c = re.sub(r"\\(mathrm|mathbf|text|left|right|,|;|!|quad|dfrac|frac|binom|operatorname)", " ", c)
                c = re.sub(r"\\([a-zA-Z]+)", r"\1", c)
                c = c.replace("{", "").replace("}", "")
                out.append(c)
            else:
                out.append(re.sub(r"<[^>]+>", " ", c))
    s = "".join(out)
    return re.sub(r"\s+", " ", _html.unescape(s)).strip()


def check(s):
    """Raise if a maths snippet cannot be rendered for the PDFs."""
    for kind, lang, c0 in _code_spans(s or ""):
        if kind != "text":
            continue
        for is_math, disp, c in _spans(c0):
            if is_math and not re.fullmatch(r"\^\{?(-?\d)\}?", c):
                mathtex.check_math("$" + c + "$")


def dollars(s):
    """Number of $ outside code (must be even)."""
    return sum(c.count("$") for kind, _, c in _code_spans(s or "") if kind == "text")
