"""Read lens tables out of US patent text. Every table is flat text with the cells in
reading order.

``designs(guid)`` in ``check.py`` is the entry point. A design is a dict: ``rows`` (the
surface rows), ``asph`` (aspheric terms), ``P`` (printed results), ``tabs`` (the text of
the tables it came from) and ``ptxt`` (the text around them).
"""

# ruff: noqa: E501, E731, E741

import math
import re

INF = math.inf
W_INF = re.compile(
    r"(?i)^(∞|infinity|infinite|inf\.?|plano|flat|plane|infin|infin\.|1(?:\.0*)?E\+?(?:0?9|1\d|20|30)|INFINITY\*?)$"
)
NUM = re.compile(r"^[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?$")
DASH = {"—", "-", "–", "--", "..."}


def norm(t):
    t = re.sub(r"\t{3,}(?=[\d.])", " — ", t)
    t = (
        t.replace("−", "-")
        .replace("–", "-")
        .replace("—", " — ")
        .replace("\u2003", " ")
        .replace("\xa0", " ")
        .replace("×", "x")
        .replace("∘", "")
    )
    t = (
        re.sub(r"(\d)\.sup\.(st|nd|rd|th)\b", r"\1\2", t)
        .replace(".sup. ", " ")
        .replace(".sup.", "^")
        .replace(".infin.", "∞")
        .replace(".nu.", "ν")
        .replace(".omega.", "ω")
        .replace(".+-.", "±")
        .replace(".times.", "x")
        .replace(".degree.", "°")
        .replace(".degree", "°")
    )
    t = re.sub(r"\.sub\.(\w)", r"\1", t)
    t = re.sub(r"\( ?= ?[^()]{1,8}\)", "", t)
    t = re.sub(r"\bAS ?\((?:stop|Stop)\)", "Stop", t)
    t = re.sub(r"(\d)\s*[x·]\s*10\s*\^?\s*\^?\s*([-+]?\d+)", r"\1E\2", t)
    t = re.sub(r"([\d.])\s*([eE])\s*([-+])\s*(\d)", r"\1E\3\4", t)
    t = re.sub(r"1\.∞+OE\+∞", "1.0", t)
    t = re.sub(r"(\d\.\d{4,})([-+]\d\d)(?!\d)", r"\1E\2", t)
    t = re.sub(r"(\d\.\d+)D([-+]\d+)", r"\1E\2", t)
    t = re.sub(r"(\d[eE][-+])[oO](\d)", r"\g<1>0\2", t)
    t = re.sub(r"(?<![\w)])-\s+(?=\d+\.)", "-", t)
    t = re.sub(
        r"(?<=\s)(\d+)\s+(\*|\((?:[Ss]t|Ap|[Ss]top|[Aa]perture [Ss]top|ASP|asp|[Ss])\.?\))(?=\s)",
        r"\1\2",
        t,
    )
    t = re.sub(
        r"(?i)(?<=\s)(\*?\d+\*?)\s*\((?:aperture stop|aperture|diaphragm|aperture diaphragm|iris|SP|stop SP|aperture stop SP|aperture stop S|stop S|main diaphragm|stop|stop surface|aperture-stop|ape\.? stop|S)\)",
        r"\1(St)",
        t,
    )
    t = re.sub(r"(?<=\s)\*\s+(?=\d+\s)", "*", t)
    t = re.sub(
        r"\(\s*(ASP|asp|SPH|sph|Asph?\.?|aspherical|Aspherical|aspheric)\s*\)", " ", t
    )
    t = re.sub(r"\b[dD]\s*(\d*)[a-z]?\s*=\s*(?=[Vv]ariable|\([Vv]ariable)", r" ", t)
    t = re.sub(r"(?i)\b(?:D|d|DD)\s*\d*\s*\(\s*variable\s*\)", " (variable) ", t)
    t = re.sub(r"\b[dD]\s*\d*[a-z]?\s*=\s*", " ", t)
    t = re.sub(r"\b(DD|D|d)\s*[\[(]\s*(\d+)\s*[\])]", r"D(\2)", t)
    t = re.sub(r"\(\s*[Vv]ariable\s*\)|\b[Vv]ariable\b", "(variable)", t)
    return re.sub(r"\s+", " ", t)


def num(s):
    s = s.strip("()[],;*").rstrip(".") if not NUM.match(s) else s
    if W_INF.match(s):
        return INF
    if NUM.match(s):
        return float(s)
    return None


HW = re.compile(
    r"(?i)^([nνυv]\.?[de]?\d?|θgF|abbe|index|number|radius|glass|material|r|d|curvature|thickness|data\]|diameter|length|\(?mm\)?)$"
)
LAB = {
    "int": re.compile(
        r"^\*?[sS]?(\d{1,2})\*{0,2}[.]?(\((?:[Ss][Tt]|[Ss][Tt][Oo][Pp]|STO|S?doe|DOE|Ap|[Aa]perture|[Ss]|AS|ape\.? stop)\.?\)|\*|ST|S|[Aa]sp|\*\*)?\.?$"
    ),
    "S": re.compile(r"^\*?S(\d{1,2})\*?(\(.*\))?$"),
    "R": re.compile(r"^\*?[Rr](\d{1,2})\*?$"),
    "L": re.compile(r"^\*?L(\d{1,2})[SR]\d$"),
}
WORDSTOP = re.compile(
    r"(?i)^(\(?stop\)?,?|sto|ast|ape\.?|\(?aperture|st|st\.|\(st\)|\(sp\)|\(?diaphragm\)?|\(?iris\)?)$"
)


def label(tok, style):
    m = LAB[style].match(tok)
    return int(m[1]) if m else None


def relabel(T):
    """S11 S12 S21 S22 (lens and side) or S21 S22 .. S210 (example and number) -> S1 S2 S3 .."""
    out = []
    M = {}
    for x in T:
        L = list(dict.fromkeys(re.findall(r"(?<![\w])S(\d{2,3})(?=\*? )", x)))
        if (
            len(L) >= 6
            and not re.search(r"(?<![\w])S\d\*? ", x)
            and re.search(r"1\.[4-9]\d", x)
            and L[:2] in ([f"{a}{b}" for b in "12"] for a in "123456789")
        ):
            M = {a: str(i + 1) for i, a in enumerate(L)}
        out.append(
            re.sub(r"(?<![\w])S(\d{2,3})(?=\*? )", lambda m: "S" + M.get(m[1], m[1]), x)
            if M
            else x
        )
    return out


def lens_rows(t, first=None):
    """Return (rows, header). Each row: label, numbers, words."""
    tk = norm(t).split(" ")
    best = None
    for style in ("S", "R", "int"):
        seq = []
        for start in range(len(tk)):
            n0 = label(tk[start], style)
            if n0 is None or (n0 > 1 if first is None else n0 != first):
                continue
            if (
                style == "int"
                and start + 1 < len(tk)
                and re.match(r"(?i)^(mm|deg\.?|degrees?|°|=)$", tk[start + 1])
            ):
                continue
            nx = [num(x) for x in tk[start + 1 : start + 6]]
            if style == "int" and not any(
                v is not None and ("." in x or v == INF)
                for v, x in zip(nx, tk[start + 1 : start + 6])
            ):
                continue
            seq = [(n0, start)]
            i = start + 1
            while i < len(tk):
                n = label(tk[i], style)
                ok = n is not None and (
                    n == seq[-1][0] + 1
                    or n == seq[-1][0] + 2
                    and any(
                        WORDSTOP.match(x) and (style != "int" or W_INF.match(y))
                        for x, y in zip(
                            tk[seq[-1][1] + 2 : i], tk[seq[-1][1] + 3 : i + 1]
                        )
                    )
                )
                if ok and style == "int":
                    fol = tk[i + 1 : i + 6]
                    ok = False
                    # number words like "Lens 1" are not labels
                    if tk[i - 1].lower() in (
                        "lens",
                        "plate",
                        "element",
                        "group",
                        "prism",
                        "filter",
                        "glass",
                        "example",
                        "embodiment",
                        "mirror",
                        "table",
                        "no.",
                    ) and not (
                        tk[i - 1].lower() in ("filter", "glass", "plate")
                        and fol
                        and W_INF.match(fol[0])
                        and n == seq[-1][0] + 1
                        and num(fol[1] if len(fol) > 1 else "") is not None
                    ):
                        ok = False
                    else:
                        for q, x in enumerate(fol):
                            v = num(x)
                            if (
                                v is not None
                                and "." not in x
                                and v != INF
                                and SKIPW.match(tk[i + q])
                            ):
                                continue
                            if v is not None and ("." in x or v == INF or abs(v) >= 10):
                                ok = True
                                break
                            if v is not None:
                                break
                    if ok and i - seq[-1][1] < 2:
                        ok = False
                if ok:
                    seq.append((n, i))
                i += 1
            if len(seq) >= 4 and (
                best is None
                or best[0] == style
                and (
                    len(seq) > len(best[1])
                    or len(seq) == len(best[1])
                    and any(HW.match(x) for x in tk[best[1][0][1] : start])
                )
            ):
                best = (style, seq)
        seq = []
        if best and best[0] == style and len(best[1]) >= 6:
            break
        if len(seq) >= 4 and (
            best is None or len(seq) > len(best[1]) + (0 if style != "int" else 0)
        ):
            best = (style, seq)
    if not best:
        return None
    style, seq = best
    rows = []
    head = " ".join(tk[: seq[0][1]])
    for j, (n, i) in enumerate(seq):
        e = seq[j + 1][1] if j + 1 < len(seq) else min(len(tk), i + 26)
        rows.append((n, tk[i], tk[i + 1 : e]))
    return style, rows, head, tk[seq[0][1] - 12 if seq[0][1] > 12 else 0 : seq[0][1]]


SKIPW = re.compile(
    r"(?i)^(lens|plate|element|group|prism|filter|cover|glass|L|G|No\.?|IR|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|mirror|sensor|image)$"
)


def parse_row(toks, conic_col, foc_col, ea_first, glassnames=True):
    vals = []
    words = []
    i = 0
    extra = None
    stop = False
    while i < len(toks):
        x = toks[i]
        if WORDSTOP.match(x):
            stop = True
            if any(v is not None for v in vals) and len(vals) >= 2:
                # an unnumbered stop row after this row
                rest = [num(y) for y in toks[i + 1 : i + 5]]
                rest = [v for v in rest if v is not None]
                if rest and rest[0] == INF and len(rest) >= 2:
                    extra = rest[1]
                    stop = False
                    break
                stop = True
            i += 1
            continue
        if x in DASH:
            vals.append(None)
            i += 1
            continue
        if len(vals) == 1 and re.match(r"^\(?(?:B\.?[Ff]\.?|Bf|bf|fB|BFL)\)?$", x):
            vals.append(None)
            break
        if len(vals) == 1 and re.match(r"^d_?G?\d+$", x):
            vals.append("var:?")
            i += 1
            continue
        m = re.match(r"^(\d+\.\d+)[-~](\d+\.\d+)(?:[-~](\d+\.\d+))?$", x)
        if m and len(vals) == 1:
            vals.append("rng:" + ":".join(q for q in m.groups() if q))
            i += 1
            continue
        v = num(x)
        if v is not None:
            if (
                words
                and SKIPW.match(words[-1])
                and i > 0
                and toks[i - 1] == words[-1]
                and re.match(r"^\d{1,2}$", x)
            ):
                i += 1
                continue
            vals.append(v)
        else:
            if (
                re.match(
                    r"(?i)^(image|img|ima|imaging|note|the|where|in|reference|aspher|table|various|zoom|table-us.*|\[.*)$",
                    x,
                )
                and len(vals) >= 2
            ):
                break
            if (
                re.match(
                    r"^\(?(D|d|DD|S)\(?\d+\)?\)?$|^(D|d)\d+$|^\(?(?i:variable)|^\(D", x
                )
                and len(vals) == 1
            ):
                vals.append("var:" + (re.sub(r"\D", "", x) or "?"))
            if (
                re.match(
                    r"(?i)^(various|focal|zoom|fno\.?|f-?number|specifications?)$", x
                )
                and vals
            ):
                break
            words.append(x)
        i += 1
    if ea_first and vals:
        vals = vals[1:]
    return vals, words, stop, extra


def lens(t, first=None):
    r = lens_rows(t, first)
    if not r:
        return None
    style, rows, head, _ = r
    h = head.lower()
    conic = bool(re.search(r"conic|\bk\b", h))
    foc = "focal" in h or re.search(r"\bfi?\b *$", h) is not None
    ir = not re.search(r"(?i)abbe|[vνυ] ?[dei]|\bV\b|dispers|v-?(value|number)", head)
    ea = bool(re.search(r"\bEA\b.*\bR\b", head))
    out = []
    obj = INF
    # stop or object before the first numbered row
    m = re.search(
        r"(?i)\b(stop|sto|ast|aperture|S1)\s+(?:spherical |sphere |lens )*(∞|infinity|infinite|plano|flat)\s+(-?\d*\.\d+|0)(?: Lens \d+| Lens| First lens| First| L1)?\s*$",
        head,
    )
    if m:
        out.append(
            dict(
                n="stop",
                R=INF,
                D=float(m[3]),
                nd=None,
                vd=None,
                stop=True,
                k=None,
                f=None,
                w="",
            )
        )
    if style == "R":
        m = re.search(r"(?i)\bS1\s+(∞|infinity)\s+(-?\d*\.\d+)\s*$", head)
        if m and not out:
            out.append(
                dict(
                    n="stop",
                    R=INF,
                    D=float(m[2]),
                    nd=None,
                    vd=None,
                    stop=True,
                    k=None,
                    f=None,
                    w="",
                )
            )
    for n, lab, toks in rows:
        vals, words, stop, extra = parse_row(toks, conic, foc, ea)
        if n == 0 or re.search(r"(?i)^(obj|object)", " ".join(words[:1])):
            fin = [v for v in vals if isinstance(v, float) and v != INF]
            if n == 0 and (
                stop or re.search(r"(?i)\((st|sto|stop)\)", lab) or fin and fin[-1] <= 0
            ):
                out.append(
                    dict(
                        n="stop",
                        R=INF,
                        D=fin[-1] if fin else 0.0,
                        nd=None,
                        vd=None,
                        stop=True,
                        k=None,
                        f=None,
                        w="",
                    )
                )
                continue
            if fin and n == 0:
                obj = fin[-1] if fin else INF
            if n == 0 or not fin:
                continue
        if not vals:
            continue
        if (
            len(vals) == 1
            and re.search(r"(?i)\((st|s|ape.*|stop)\)", lab)
            and isinstance(vals[0], float)
            and vals[0] != INF
        ):
            vals = [INF] + vals
        if (
            len(vals) == 1
            and stop
            and isinstance(vals[0], float)
            and vals[0] != INF
            and abs(vals[0]) < 60
        ):
            vals = [INF] + vals
        rng = None
        if len(vals) > 1 and isinstance(vals[1], str) and vals[1].startswith("rng"):
            rng = [float(q) for q in vals[1][4:].split(":")]
            vals[1] = "var:?"
        R = vals[0] if isinstance(vals[0], float) else INF
        if R == 0:
            R = INF
        rest = vals[1:]
        D = rest[0] if rest else None
        rest = rest[1:]
        nd = vd = f = k = None
        j = 0
        fl = [v for v in rest]
        for j, v in enumerate(fl):
            if (
                isinstance(v, float)
                and 1.25 < v < 4.2
                and (j == 0 or fl[j - 1] is None or j <= 1)
            ):
                nd = v
                while (
                    j + 2 < len(fl)
                    and isinstance(fl[j + 1], float)
                    and abs(fl[j + 1] - v) < 0.06
                    and isinstance(fl[j + 2], float)
                    and fl[j + 2] != INF
                ):
                    fl.pop(j + 1)
                nxt = fl[j + 1] if j + 1 < len(fl) else None
                if isinstance(nxt, float) and 2.5 < nxt < (1500 if v > 2.2 else 130):
                    vd = nxt
                    fl = fl[j + 2 :]
                elif ir:
                    fl = fl[j + 1 :]
                else:
                    nd = None
                break
        tail = [v for v in fl if isinstance(v, float)]
        if conic and tail:
            k = tail[-1] if tail[-1] != INF else 0.0
            tail = tail[:-1]
        if foc and nd and tail:
            f = tail[0]
        asp = "*" in lab or bool(re.search(r"(?i)asp", " ".join(toks)))
        st = stop or bool(re.search(r"(?i)\(?st|stop|AS\b", lab.strip("sS")))
        out.append(
            dict(
                n=n,
                R=R,
                D=D,
                nd=nd,
                vd=vd,
                stop=st,
                k=k,
                f=f,
                w=" ".join(words)[:40],
                asp=asp,
                rng=rng,
                ape=bool(
                    re.search(
                        r"(?i)\bape|\bast\b|\bsto\b|iris|diaph",
                        lab + " " + " ".join(toks),
                    )
                ),
            )
        )
        if extra is not None:
            out.append(
                dict(
                    n="stop",
                    R=INF,
                    D=extra,
                    nd=None,
                    vd=None,
                    stop=True,
                    k=None,
                    f=None,
                    w="",
                )
            )
    return dict(style=style, rows=out, obj=obj, head=head)


CO = re.compile(r"^(?:(?:[AaCB]|α|C)?[_(]?(\d{1,2})(?:th|TH|\))?(?:[- ]?order)?[=:]?)$")


def coef(tok, letters):
    x = tok.rstrip("=:,")
    if re.match(r"^(k|K|κ|KA|cc|CC|Conic|conic|Cone|cone)$", x):
        return "KA" if x == "KA" else "k"
    m = re.match(r"^(?:[AaCcEDGα]|AD|AE|AR|A_|RA|Am|a_)\(?(\d{1,2})\)?$", x)
    if m:
        return int(m[1])
    m = re.match(r"^(\d{1,2})(?:th|TH|nd|st|rd)$", x)
    if m:
        return int(m[1])
    if letters and re.match(r"^[A-HJ-PI]$", x):
        return x
    return None


TENS = {"twenty": 20, "thirty": 30, "forty": 40}
ORD = "first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth".split()
ONES = "first second third fourth fifth sixth seventh eighth ninth".split()
TEENS = "tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth".split()


def words(t):
    t = re.sub(
        r"(?i)\b(twenty|thirty|forty)[- ](" + "|".join(ONES) + r")\b",
        lambda m: (
            str(
                {"t": 20 if m[1][1] in "wW" else 30, "f": 40}[m[1][0].lower()]
                + ONES.index(m[2].lower())
                + 1
            )
            + "th"
        ),
        t,
    )
    t = re.sub(r"(?i)\bthirtieth\b", "30th", re.sub(r"(?i)\bfortieth\b", "40th", t))
    return re.sub(
        r"(?i)\b(" + "|".join(TEENS) + r")\b",
        lambda m: str(TEENS.index(m[1].lower()) + 10) + "th",
        t,
    )


def asph(t, style, labels, short=None):
    t = re.sub(
        r"(?i)(\d+)(?:st|nd|rd|th) ([kκ] ?=? ?-?[\d.]+(?:E[-+]?\d+)?) surface",
        r" \1 \2 ",
        words(re.sub(r"\s+", " ", t))
        if re.search(r"(?i)(twenty|thirty)-\w+ k ?=", t)
        else words(t),
    )
    t = t.replace(".kappa.", " κ ")
    """dict label -> {k, n: value}"""
    s = norm(t)
    s = re.sub(r"(?i)\b([AC])\s+(\d{1,2})\s*=", r"\1\2=", s)
    s = re.sub(r"=(?=\S)", "= ", s)
    s = re.sub(r"\s+=", "=", s)
    s = re.sub(
        r"\b(\d{1,2})(?:st|nd|rd|th)((?: -?[\d.]+(?:E[-+]?\d+)?){3,12}) surface",
        r"\1\2",
        s,
    )
    s = re.sub(
        r"(?i)\b(twenty|thirty|forty)-(\w+) surface:?",
        lambda m: (
            " %d "
            % (
                TENS[m[1].lower()]
                + (ORD.index(m[2].lower()) + 1 if m[2].lower() in ORD else 0)
            )
        ),
        s,
    )
    s = re.sub(r"(?i)\bthirtieth surface", " 30 ", s)
    s = re.sub(
        r"(?i)((?:(?:%s) ){2,})((?:surface ){2,})" % "|".join(ORD),
        lambda m: (
            " ".join(str(ORD.index(w.lower()) + 1) for w in m[1].split()) + " "
            if len(m[1].split()) == len(m[2].split())
            else m[0]
        ),
        s,
    )
    s = re.sub(
        r"(?i)\b(first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|thirteenth|fourteenth|fifteenth|sixteenth|seventeenth|eighteenth|nineteenth|twentieth) surface:?",
        lambda m: " %d " % (ORD.index(m[1].lower()) + 1),
        s,
    )
    s = re.sub(r"(?i)(\d{1,2})(?:st|nd|rd|th) surface:?", r" \1 ", s)
    s = re.sub(r"((?: \d{1,2})+)(?: —)+(?= [kK])", r"\1", s)
    s = re.sub(r" +", " ", s)
    s = re.sub(r"(?i)\b(conic|cone) (constant|coefficient)s?(?: ?\(?[kK]\)?)?", " k ", s)
    s = re.sub(
        r"(?i)(\d{1,2})(?:th|rd|st|nd)[- ](?:order|degree)(?: (?:coefficient|term))?(?: ?\(?[A-Z]\)?(?= ))?",
        r"\1th",
        s,
    )
    m = re.search(
        r"((?:\bA\d+ ){2,})\d{1,2} [Kkκ] ?=? ?-?[\d.]+(?:E[-+]?\d+)?(?: -?[\d.]+(?:E[-+]?\d+)?){2,}",
        s,
    )
    if m:
        s = (
            s[: m.start()]
            + "k "
            + m[1]
            + re.sub(r"( \d{1,2}) [Kkκ] ?=? ", r"\1 ", " " + s[m.end(1) :])
        )
    tk = [x for x in s.split(" ") if x]
    letters = not re.search(r"\bA\(?4\b|\b4th\b|\ba4\b|\bA_4\b", s)
    lab = lambda x: label(x, style) if label(x, style) in labels else None
    if style == "S":
        lab2 = lambda x: (
            lab(x)
            if lab(x) is not None
            else (label(x, "int") if label(x, "int") in labels and "." not in x else None)
        )
    else:
        lab2 = lab
    out = {}
    mode = None
    cols = []
    i = 0
    n = len(tk)

    def put(l, c, v):
        if v is None or v == INF:
            v = 0.0
        out.setdefault(l, {})
        if c not in out[l] or out[l][c] == 0:
            out[l][c] = v

    while i < n:
        x = tk[i]
        c = coef(x, letters)
        if c is not None:
            j = i
            cs = []
            while j < n and coef(tk[j], letters) is not None:
                cs.append(coef(tk[j], letters))
                j += 1
            if len(cs) >= 2:
                mode = "row"
                cols = cs
                i = j
                continue
            if mode == "col" and cols:
                vals = []
                j = i + 1
                while j < n and len(vals) < len(cols):
                    if tk[j] in DASH:
                        vals.append(0.0)
                    elif num(tk[j]) is not None:
                        vals.append(num(tk[j]))
                    else:
                        break
                    j += 1
                if len(vals) == len(cols):
                    for l, v in zip(cols, vals):
                        put(l, c, v)
                    i = j
                    continue
                if vals and short is not None and isinstance(c, int):
                    short.append((tuple(cols), c, vals))
                i += 1
                continue
            if len(cs) == 1 and mode != "row":
                i += 1
                continue
        l = lab2(x)
        if l is not None:
            if mode == "row" and cols:
                vals = []
                j = i + 1
                while j < n and len(vals) < len(cols):
                    if tk[j] in DASH:
                        vals.append(0.0)
                    elif num(tk[j]) is not None and (
                        "." in tk[j]
                        or num(tk[j]) == 0
                        or "E" in tk[j].upper()
                        or len(vals) > 0
                        and lab2(tk[j]) is None
                        or cols[len(vals)] in ("k", "KA")
                    ):
                        vals.append(num(tk[j]))
                    else:
                        break
                    j += 1
                if len(vals) >= min(2, len(cols)):
                    for c, v in zip(cols, vals):
                        put(l, c, v)
                    i = j
                    continue
            # list of surfaces followed by a coefficient name
            j = i
            ls = []
            while j < n and lab2(tk[j]) is not None:
                ls.append(lab2(tk[j]))
                j += 1
            if j < n and coef(tk[j], letters) is not None:
                # single header row with following "k A4 .." means row mode
                nxt = coef(tk[j + 1], letters) if j + 1 < n else None
                if nxt is None:
                    mode = "col"
                    cols = ls
                    i = j
                    continue
        i += 1
    return out


def norm_asph(a, ka_rule=None):
    """letters -> orders, KA -> k"""
    r = {}
    for l, d in a.items():
        e = {}
        L = [c for c in d if isinstance(c, str) and len(c) == 1 and c != "k"]
        order = sorted(L)
        for c, v in d.items():
            if c == "k":
                e["k"] = v
            elif c == "KA":
                e["k"] = v - 1
            elif isinstance(c, int):
                e[c] = v
        for q, c in enumerate(order):
            e[4 + 2 * q] = d[c]
        r[l] = e
    return r
