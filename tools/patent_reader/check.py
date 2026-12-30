"""Assemble designs from the tables of a patent, trace them and compare with the printed
results. ``designs(guid)`` reads, ``check(design)`` judges one design.
"""

# ruff: noqa: E501, E731, E741

import math
import re
import time
import warnings

import numpy as np
import aspheres
import printed as pub
from patent_text import text
from raytrace import Lens
from tables import INF, asph, lens, norm_asph, relabel

warnings.simplefilter("ignore")


def rowtab(x):
    x = pub.norm(x)
    m = re.search(
        r"TABLE \d+ (?:Examples?|Embodiments?|Ex\.) ((?:[A-Za-z(][^ ]*(?: \(mm\)| No\.?| HT| sag)? (?:\+ [\w)/]+ )*){2,14}?)1 (?=-?\d*\.\d|—)",
        x,
    )
    if not m:
        return None
    hd = re.sub(r" \(mm\)", "", m[1])
    hd = re.sub(r"(?i)F[- ]?No\.?|F/#", "fno", hd)
    hd = (
        re.sub(r"(?i)IMG ?HT|Img ?H\b", "imgh", hd)
        .replace(" sag", "sag")
        .replace(" + ", "+")
        .split()
    )
    kk = len(hd)
    tk = x[m.end() - 2 :].split()
    i = 0
    rw = []
    while i < len(tk) and tk[i] == str(len(rw) + 1):
        # the next line starts at the next example number; a line with a blank cell is skipped
        j = next(
            (
                j
                for j in range(i + 2, min(i + kk + 3, len(tk)))
                if tk[j] == str(len(rw) + 2) and (j - i - 1 == kk or j - i - 1 == kk - 1)
            ),
            i + 1 + kk,
        )
        c = tk[i + 1 : j]
        try:
            rw.append(
                [None if a in ("—", "-", "–") else float(a) for a in c]
                if len(c) == kk
                else [None] * kk
            )
        except ValueError:
            break
        i = j
    return (hd, rw) if len(rw) > 1 else None


def designs(g):
    d, t = text(g)
    T = [(m.start(), m[0]) for m in re.finditer(r"TABLE-US-\d+[^\n]*", t)]
    out = []
    cur = None
    loose = []
    T = [(p, x) for (p, _), x in zip(T, relabel([x for _, x in T]))]
    rowt = []
    for p, x in T:
        rt = rowtab(x)
        if rt:
            rowt.append(rt)
            continue
        try:
            L = lens(x)
        except Exception:
            L = None
        h = re.sub(r"\s+", " ", x[:170])
        if (
            L
            and re.search(
                r"(?i)TABLE \S+ (?:.{0,40}?)(?:conic (?:coeff|const)|aspher\w* (?:surface )?(?:coeff|data)|numbers?(?:\(s\))? of|\bk A ?4|arrest point|inflexion)",
                h,
            )
            and not re.search(
                r"(?i)radius|curvature|thickness|refracti|\bn ?d\b|\bR d\b|\bvd\b|abbe", h
            )
        ):
            L = None
        if cur is not None and not L and re.search(r"(?i)\bSn\b|surface", x):
            last = [r["n"] for r in cur["L"]["rows"] if isinstance(r["n"], int)][-1]
            try:
                Q = lens(x, last + 1)
            except Exception:
                Q = None
            if Q and len(Q["rows"]) >= 3 and any(r["nd"] for r in Q["rows"]):
                cur["L"]["rows"] += Q["rows"]
                continue
        if (
            L
            and sum(1 for r in L["rows"] if r["nd"]) >= 2
            and len(
                [
                    r
                    for r in L["rows"]
                    if isinstance(r["R"], float) and math.isfinite(r["R"])
                ]
            )
            >= 3
        ):
            cur = dict(L=L, tabs=[x], pos=p)
            out.append(cur)
        elif cur is not None:
            cur["tabs"].append(x)
        loose.append(x)
    for D in out:
        q = D["L"]["rows"][-1]
        if q["R"] == INF and q["nd"] is None and re.match(r"(?i)imag", q["w"]):
            q["D"] = None  # that column is the aperture
        if D["tabs"][0].count(" 1.00000") + D["tabs"][0].count("\t1.00000") > 4:
            # "17 (Aperture stop) 3.263 1.00000": thickness and index of air
            for q in D["L"]["rows"]:
                if (
                    q["stop"]
                    and q["D"] == 1.0
                    and q["nd"] is None
                    and isinstance(q["R"], float)
                    and 0 < q["R"] < INF
                ):
                    q["R"], q["D"] = INF, q["R"]
    for i, D in enumerate(out):
        L = D["L"]
        labs = {r["n"] for r in L["rows"]}
        a = {}
        D["short"] = []
        z = t[D["pos"] : out[i + 1]["pos"] if i + 1 < len(out) else D["pos"] + 12000]
        if not re.search(r"(?i)A ?_?4|4th|\bE-0\d", " ".join(D["tabs"])):
            z = re.sub(r"TABLE-US-\d+[^\n]*", "", z)
            m = re.search(r"(?i)(?:surface|lens)[^=]{0,40}\n?\s*(?:K|k|κ|A4|A_4)\s*=", z)
            if m:
                D["tabs"].append(
                    "Aspheric "
                    + z[max(0, m.start() - 12) : m.start() + 6000]
                    .replace("\n", " ")
                    .replace(",", " ")
                    .replace(";", " ")
                )
        for x in D["tabs"]:
            if x is D["tabs"][0] and not re.search(r"(?i)aspher|A\.?4|conic|\bK\b", x):
                continue
            for l, v in asph(
                x if x is not D["tabs"][0] else asph_part(x), L["style"], labs, D["short"]
            ).items():
                e = a.setdefault(l, {})
                for c, w in v.items():
                    if c not in e or e[c] == 0:
                        e[c] = w
        for e in a.values():
            o = sorted(c for c in e if isinstance(c, int) and e[c])
            for u, v in zip(o, o[1:]):
                if v - u > 5 and v > 16:
                    for c in o[o.index(v) :]:
                        del e[c]
                    break
            u = [c for c in e if isinstance(c, int) and e[c]]
            if len(u) > 3 and sum(c % 2 for c in u) == 1:
                for c in [c for c in u if c % 2]:
                    del e[c]
            for c in [
                c
                for c in u
                if c > 4
                and c in e
                and abs(e[c]) >= 1
                and max((abs(e[q]) for q in u if q < c and q in e), default=1) < 1e-2
            ]:
                del e[c]
            # numbers of surfaces and groups taken for coefficients
            if any(isinstance(c, int) and c < 4 and abs(w) >= 0.5 for c, w in e.items()):
                for c in [
                    c
                    for c, w in e.items()
                    if isinstance(c, int) and (c < 4 or c % 2 or abs(w) >= 0.5)
                ]:
                    del e[c]
        odd = {c for e in a.values() for c in e if isinstance(c, int) and c % 2 and e[c]}
        if a and not odd:
            D["short"] = [
                q
                for q in D["short"]
                if q[1] % 2 == 0
                or not any(isinstance(c, int) for e in a.values() for c in e)
            ]
        D["short"] = [
            q
            for q in D["short"]
            if q[1] > 2 and not any(a.get(l, {}).get(q[1]) for l in q[0])
        ]
        D["asph"] = a
        whole = t[D["pos"] : out[i + 1]["pos"] if i + 1 < len(out) else D["pos"] + 12000][:12000]
        first, rest = aspheres.split(D["tabs"][0])
        ints = {n for n in labs if isinstance(n, int)}
        need = aspheres.marked(first, ints)
        D["need"], D["whole"] = need, whole
        if need - set(a) or need and set(a) - need or not aspheres.terms(a):
            rest += " " + whole[len(D["tabs"][0]) :]
            b, short = aspheres.read(rest + " " + aspheres.of_example(D["tabs"][0], t[D["pos"] :]), ints)
            if len(aspheres.terms(b) & (need or ints)) >= max(len(aspheres.terms(a) & (need or ints)), 1):
                D["second"] = b, short
        NA = [
            x
            for j, x in enumerate(D["tabs"])
            if j == 0
            or not re.search(r"(?i)aspher|\bK:? .*E-\d\d|\bk(?: -?[\d.]+){3,} A ", x)
            or re.search(r"(?i)focal|f-?num|fno", x)
        ]
        D["ptxt"] = " ".join(NA)
        P = pub.one(D["ptxt"])
        D["P"] = P
        e = out[i + 1]["pos"] if i + 1 < len(out) else D["pos"] + 20000
        b = max(out[i - 1]["pos"] if i else 0, D["pos"] - 3000)
        par = t[D["pos"] : e]
        par2 = t[b : D["pos"]]
        z = re.sub(r"TABLE-US-\d+[^\n]*", "", par2)[-700:].replace("\n", " ")
        if re.search(r"(?<![\w/])f ?= ?\d+\.?\d* ?mm", z):
            # specifications as running text just before the table
            for a, b in pub.one(z[z.rindex("f=") if "f=" in z else 0 :]).items():
                if a != "fi":
                    P[a] = b
            P["src_f"] = "before"
        for z in (par, par2):
            z = re.sub(r"TABLE-US-\d+[^\n]*", "", z)
            z = re.sub(
                r"(?i)(total|overall|effective) focal length F\d ", r"\1 focal length ", z
            )
            for k, rx in (
                (
                    "f",
                    r"(?i)focal length(?: \(?EFL\)?)?(?: \(?f[\'′]?\)?)?(?: of the (?:optical |imaging |camera |entire |whole |lens |image |photographic |photographing |capturing |zoom |projection |objective |eyepiece |ocular )*(?:lens(?:es)?|system|assembly|objective|eyepiece)?(?: \w+){0,2})?(?:,? (?:f|F|EFL))? ?(?:is|=|of|was|:|may be)(?: about| approximately| equal to)? ?(\d+\.?\d*) ?(?:mm|millim)",
                ),
                (
                    "hfov",
                    r"(?i)half[- ](?:field[- ]of[- ]view|angle of view|field angle|FOV)[^.;]{0,60}?(?:is|=) ?(\d+\.?\d*) ?(?:°|deg)",
                ),
                (
                    "fno",
                    r"(?i)f-?(?:number|no\.?)[^.;]{0,40}?(?:is|=) ?(?:F/)?(\d+\.?\d*)",
                ),
            ):
                if k not in P:
                    m = re.search(rx, z)
                    if m:
                        P[k] = float(m[1])
                        P["src_" + k] = "text"
    n = len(out)
    if n > 1:
        for x in loose:
            for D, c in zip(out, pub.columns(x, n)):
                for k, v in c.items():
                    if k == "fi":
                        for a, b in v.items():
                            D["P"]["fi"].setdefault(a, b) if n < 2 else D["P"][
                                "fi"
                            ].__setitem__(a, b)
                    elif not (D["P"].get("src_f") == "before" and k in D["P"]):
                        D["P"][k] = v
    # one line per example: "Example f TTL SL F No. IMG HT FOV 1 4.388 5.470 ..."
    for hd, rw in rowt:
        if max(len(w) for _, w in rowt) not in (n, n - 1, n - 2, n - 3) or n < 2:
            continue
        for D, r in zip(out, rw):
            q = {a: b for a, b in zip(hd, r) if b is not None}
            if "f" in q and D["P"].get("src_f") not in ("before", "text"):
                D["P"]["f"] = q["f"]
                D["P"]["src_f"] = "rows"
            for a, b in (
                ("TTL", "ttl"),
                ("TL", "ttl"),
                ("OAL", "ttl"),
                ("fno", "fno"),
                ("imgh", "imgh"),
                ("BFL", "bf"),
            ):
                if a in q:
                    D["P"].setdefault(b, q[a])
            if "HFOV" in q:
                D["P"]["hfov"] = q["HFOV"]
                D["P"].pop("fov", None)
            elif "FOV" in q:
                D["P"]["fov"] = q["FOV"]
                D["P"]["hfov"] = q["FOV"] / 2
            e = {int(a[1:]): b for a, b in q.items() if re.fullmatch(r"f\d", a) and b}
            if e:
                D["P"]["fi"] = e
                for r_ in D["L"]["rows"]:
                    r_["f"] = None
    if (
        n > 1
        and any("f" not in D["P"] for D in out)
        and not any(isinstance(q["D"], str) for D in out for q in D["L"]["rows"])
    ):
        # the examples spread over several tables, or with comparative examples after them
        at = 0
        lens_t = {id(D["tabs"][0]) for D in out}
        for x in loose:
            if id(x) in lens_t or at >= n:
                continue
            m = re.search(
                r"(?<![\w/|*(+-])(?:f|EFL|focal length|F)(?: ?\(?mm\)?)?((?: -?\d+\.\d+){2,12})(?= |$)",
                pub.norm(x).replace("=", " "),
            )
            if not m:
                continue
            k = len(m[1].split())
            for D, c in zip(out[at : at + k], pub.columns(x, k)):
                if "f" in D["P"]:
                    continue
                for a, v in c.items():
                    if a == "fi":
                        D["P"]["fi"] = {**D["P"]["fi"], **v}
                    else:
                        D["P"][a] = v
            at += k
    return d, out


def asph_part(x):
    m = list(re.finditer(r"(?i)aspher[a-z]*", x))
    return x[m[-1].start() :] if m and len(m) > 1 else (x[m[0].start() :] if m else x)


def build(D, kmode="k", V=None):
    rows = [dict(r) for r in D["L"]["rows"]]
    for r in rows:
        if V and isinstance(r["D"], str):
            q = r["n"] if r["D"][4:] == "?" else int(r["D"][4:])
            r["D"] = V.get(q, r["D"])
    rows = rows
    R = []
    T = []
    n = []
    v = []
    k = []
    A = []
    stop = None
    foc = []
    nm = []
    # drop a trailing image row
    while (
        len(rows) > 3
        and rows[-1]["R"] == INF
        and rows[-1]["nd"] is None
        and (
            rows[-1]["D"] is None
            or rows[-1]["D"] == INF
            or re.search(r"(?i)image|sensor", rows[-1]["w"])
        )
        and rows[-2]["nd"] is None
    ):
        rows = rows[:-1]
    if rows[-1]["D"] == 0.0 and rows[-1]["nd"] is None:
        rows[-1]["D"] = None
    a0 = norm_asph(D["asph"])
    for r in rows:
        if isinstance(r["D"], str):
            return None, "zoom"
        e = dict(a0.get(r["n"], {}))
        kk = e.pop("k", r["k"] or 0.0)
        if kmode == "ka" and "k" in a0.get(r["n"], {}):
            kk -= 1
        if r["stop"] and (stop is None or r.get("ape") and not rows[stop].get("ape")):
            stop = len(R)
        R.append(r["R"])
        T.append(r["D"] if r["D"] not in (None, INF) else None)
        n.append(r["nd"] or 1.0)
        v.append(r["vd"])
        k.append(kk)
        A.append(e)
        foc.append(r["f"])
        nm.append(r["n"])
    how = "printed" if stop is not None else ""
    if stop is None:
        q = [
            j
            for j in range(1, len(R) - 1)
            if R[j] == INF and n[j] == 1.0 and n[j - 1] == 1.0
        ]
        if len(q) == 1:
            stop = q[0]
            how = "the only plane surface in air"
    for j in range(min(3, len(T) - 1)):
        if T[j] is None and R[j] == INF and n[j] == 1.0:
            T[j] = 0.0
    if any(x is None for x in T[:-1]):
        return None, "thickness"
    pend = T[-1]
    T[-1] = T[-1] or 0.0
    l = Lens(R, T, n, k, A, stop if stop is not None else 0, D["L"]["obj"])
    l.v = v
    l.foc = foc
    l.names = nm
    l.hasimg = pend is not None
    l.stopfound = stop is not None
    l.stophow = how
    return l, ""


def tol(p, s=None):
    return max(
        abs(p) * 0.004,
        0.006,
        0.51 * 10 ** -len(repr(float(p)).split(".")[1])
        if "e" not in repr(float(p)) and abs(p) < 30
        else 0,
    )


BUD = [120.0]  # seconds left for the search of blank cells in this patent


def missing(D):
    """Are there surfaces marked as aspheric without terms, or terms that nobody could read?"""
    if D.get("need"):
        return bool(D["need"] - set(D["asph"]))
    return not D["asph"] and len(re.findall(r"[1-9]\d*[Ee][-−+]\d|10\.sup\.-", D["whole"])) > 3


def check(D):
    """Tries both readings of the aspheric terms, if there are two, and keeps the sharper one."""
    r = check_asph(D)
    if "second" in D:
        E = dict(D)
        E["asph"], E["short"] = D["second"]
        q = check_asph(E)
        axis = lambda x: next((s for s in x.get("sp") or [9] if s == s), 9)
        if q["ok"] and (missing(D) or not r["ok"] or axis(q) < axis(r)):
            D.update(E)
            r = q
    D["terms_missing"] = missing(D)
    return r


def check_asph(D):
    S = D.get("short")
    if not S or len(S) > 24:
        return check0(D)
    # Blank cells are lost in the text, so a line may have fewer numbers than surfaces.
    # A surface without a term has no higher ones either, which leaves few readings. Take the sharpest.
    import itertools

    G = {}
    for cols, c, v in S:
        G.setdefault(cols, {})[c] = v

    def nest(cols, T):
        res = [[]]
        for c in sorted(T):
            new = []
            for r in res:
                P = r[-1] if r else tuple(range(len(cols)))
                for q in itertools.combinations(P, len(T[c])):
                    new.append(r + [q])
            res = new[:1500]
        return [
            [(cols[i], c, x) for q, c in zip(r, sorted(T)) for i, x in zip(q, T[c])]
            for r in res
        ]

    opts = [nest(k, T) for k, T in G.items()]
    n = 1
    for o in opts:
        n *= len(o)
    if n == 0:
        return check0(D)
    # improve one group of surfaces at a time, looking on and off the axis
    o_ = sorted(range(len(opts)), key=lambda j: list(G)[j])
    pick = [o[0] for o in opts]
    km = "ka" if re.search(r"κ|\.kappa\.", " ".join(D["tabs"])) else "k"

    def make(pick):
        E = dict(D, asph={a: dict(b) for a, b in D["asph"].items()})
        for g in pick:
            for l, c, x in g:
                E["asph"].setdefault(l, {})[c] = x
        return E

    def score(pick, best=1e9):
        l, e = build(make(pick), km)
        if l is None:
            return 1e9
        f = abs(l.efl())
        h = D["P"].get("hfov") or 0
        q = 0.0
        if not (math.isfinite(f) and f):
            return 1e9
        for a in (0, 0.7 * h) if h and h < 60 and l.stopfound else (0,):
            if q > best:
                return q
            o = l.field(a, f / (D["P"].get("fno") or 4), n=4)
            if o is None:
                q += 1
                continue
            x, y = o[:2]
            g = np.isfinite(x)
            q += (
                1
                if g.mean() < 0.3
                else min(
                    1,
                    float(np.sqrt(((x[g]) ** 2 + (y[g] - y[g].mean()) ** 2).mean())) / f,
                )
                + (~g).mean()
            )
        return q

    cur = score(pick)
    t0 = time.time()
    for _ in range(3):
        was = cur
        for j in o_:
            if len(opts[j]) < 2:
                continue
            for o in opts[j]:
                if time.time() - t0 > min(15, BUD[0]):
                    break
                p = pick[:j] + [o] + pick[j + 1 :]
                q = score(p, cur)
                if q < cur:
                    cur, pick = q, p
        if cur >= was * 0.98 or cur < 2e-3:
            break
    BUD[0] -= time.time() - t0
    E = make(pick)
    D["asph"] = E["asph"]
    D["blank"] = n
    return check0(D)


def check0(D):
    ks = {
        (r["n"] if r["D"][4:] == "?" else int(r["D"][4:]))
        for r in D["L"]["rows"]
        if isinstance(r["D"], str)
    }
    if not ks:
        return check1(D)
    r = check2(D, ks, -1)
    if not r["ok"]:
        q = check2(D, ks, 0)
        if q["ok"] or "l" in q and "l" not in r:
            return q
    return r


def check2(D, ks, which):
    txt = " ".join(D["tabs"])
    V = pub.variables(" ".join(D["tabs"][1:]), ks, which) if len(D["tabs"]) > 1 else {}
    for q, v in pub.variables(txt, ks, which).items():
        V.setdefault(q, v)
    txt = D["ptxt"]
    G = {r["n"]: r["rng"] for r in D["L"]["rows"] if r.get("rng")}
    if G:
        V.update(G)
        txt = re.sub(
            r"(\d\.\d+|\d{2,}) ?[-~] ?(\d+\.?\d*)(?: ?[-~] ?(\d+\.?\d*))?",
            lambda m: " ".join(q for q in m.groups() if q),
            txt,
        )
    if set(V) != ks:
        return dict(ok=False, why="zoomvars")
    nc = min(len(v) for v in V.values())
    M = pub.multi(txt, nc)
    if "f" not in M:
        tx = re.sub(
            r"(?<![\w.])(\d+\.?\d*)°? ?(?:[-~]|to) ?(\d+\.?\d*)°?(?: ?(?:[-~]|to) ?(\d+\.?\d*)°?)?",
            lambda m: " ".join(q for q in m.groups() if q),
            pub.norm(txt),
        )
        Q = pub.multi(tx, nc)
        if "f" in Q:
            M = Q
    if "f" not in M:
        for m in range(nc - 1, 1, -1):
            M = pub.multi(txt, m)
            if "f" in M:
                nc = m
                break
    if "f" not in M:
        nc = 1
        M = {}
    O = pub.variables(" ".join(D["tabs"]), {0}, which).get(0) if nc > 1 else None
    keep = [
        i for i in range(nc) if not O or len(O) < nc or i >= len(O) or O[i] == INF
    ] or [0]
    if (
        re.search(
            r"(?i)infinit\w*[^=]{0,60}\b(close|closest|finite|near|short distance|macro|minimum)|close[- ]dist|\(-1\.00?:1\)|focus(?:s?ing|ed) (?:up)?on (?:an? )?(?:close|near|short|infin)",
            " ".join(D["tabs"][:4]),
        )
        and nc < 4
        and not (
            nc == 3
            and re.search(r"\bW M T\b|(?i:\bwide|telephoto)", txt)
            and re.search(r" f(?: -?\d+\.\d+){3}(?= |$)", pub.norm(txt))
        )
    ):
        keep = keep[:1]
    m = re.search(r"(?i)((?: \S+-infinity){1,3})(?: \S+-\d+\.?\d* ?mm){1,3}", txt)
    if m:
        keep = keep[: len(m[1].split())]
    rs = []
    for i in keep:
        P = dict(D["P"])
        P["fi"] = {}
        for k in ("f", "fno", "hfov", "imgh", "bf", "ttl"):
            if k in M:
                P[k] = M[k][i]
            elif k in ("imgh",):
                pass
        rs.append(check1(dict(D, P=P), {k: v[i] for k, v in V.items()}, i == keep[0]))
    r = dict(rs[0])
    r["confs"] = rs
    r["ok"] = rs[0]["ok"]
    for k in ("cmp", "good", "bad"):
        r[k] = [c for x in rs for c in x.get(k, [])]
    r["sp"] = [x for q in rs for x in q.get("sp", [])]
    r["spot"] = max([q.get("spot", 9) for q in rs])
    return r


def check1(D, V=None, spots=True):
    res = []
    for km in ("k", "ka"):
        l, e = build(D, km, V)
        if l is None:
            return dict(ok=False, why=e)
        r = evaluate(l, D, spots)
        res.append(r)
        r["km"] = km
        if not any("k" in x for x in D["asph"].values()):
            break
    ax = lambda r: [x if x == x else 9 for x in r.get("sp") or [9]][0]
    # K = 1 + conic only if that is clearly the sharper reading
    # (or, where the patent writes kappa, the other way round)
    if len(res) == 2 and res[0]["ok"] == res[1]["ok"]:
        a, b = res[::-1] if re.search(r"κ|\.kappa\.", " ".join(D["tabs"])) else res
        if ax(a) < 1 and ax(b) > ax(a) / 1.5:
            return a
    return min(
        res,
        key=lambda r: (ax(r), r.get("spot", 9) if r.get("spot") == r.get("spot") else 9),
    )


def evaluate(l, D, spots=True):
    P = D["P"] = dict(D["P"])
    f = l.efl()
    # "angle of view" may be the half or the full angle: the printed height and focal length tell
    if (
        all(isinstance(P.get(k), (int, float)) and P[k] for k in ("f", "hfov", "imgh"))
        and 0 < P["hfov"] < 89
    ):
        F = abs(P["f"])
        T = lambda a: F * math.tan(math.radians(a)) / abs(P["imgh"])
        h = P["hfov"]
        if not 0.75 < T(h) < 1.34:
            if h < 44 and T(h) < 0.6 and 0.8 < T(2 * h) < 1.2:
                P["hfov"] = 2 * h
            elif T(h) > 1.7 and 0.8 < T(h / 2) < 1.2:
                P["hfov"] = h / 2
    # a zero is the gap left after the last printed thickness, not the back focus
    if abs(P.get("bf") or 0) < 0.05:
        P.pop("bf", None)
    r = dict(l=l, f=f, ok=False, cmp=[])
    C = r["cmp"]
    if "f" in P:
        C.append(("f", P["f"], f))
    else:
        r["why"] = "no f"
    # element focal lengths: every glass block between two surfaces
    els = [
        i for i in range(l.N - 1) if l.n[i] != 1.0 and (l.c2[i] != 0 or l.c2[i + 1] != 0)
    ]
    r["els"] = els
    fe = [l.efl_air(i, i + 2) for i in els]
    for q, i in enumerate(els):
        if l.foc[i] is not None and l.foc[i] != INF:
            C.append((f"fe{q + 1}", l.foc[i], fe[q]))
    if P["fi"] and not any(c[0].startswith("fe") for c in C):
        if max(P["fi"]) <= len(els):
            E = [(f"fe{q}", x, fe[q - 1]) for q, x in P["fi"].items() if q >= 1]
            # f1, f2 ... are group focal lengths if most of them differ from the elements
            if len(E) >= len(els) or sum(
                abs(c[2] - c[1]) < 0.02 * abs(c[1]) for c in E
            ) * 2 > len(E):
                C += E
    b = l.bfl()
    r["bfl"] = b
    if not l.hasimg:
        l.t[-1] = b
    if "bf" in P:
        # from the last surface, or from the last surface with power (through the cover glass or in air)
        q = max(i for i in range(l.N) if l.c2[i] or l.A[i])
        W = {
            "bf": b,
            "bfg": sum(l.t[q:-1]) + b,
            "bfa": sum(t / n for t, n in zip(l.t[q:-1], l.n[q:-1])) + b,
        }
        j = min(W, key=lambda j: abs(W[j] - P["bf"]))
        C.append((j, P["bf"], W[j]))
    r["defoc"] = l.t[-1] - b
    fno = P.get("fno")
    r["spot"] = float("nan")
    r["assumed"] = not fno
    if not fno:
        fno = (
            2 / P["na"] / 2
            if P.get("na") and 0.01 < P["na"] < 0.95 and False
            else max(4.0, abs(f) / 60)
        )
    if f and math.isfinite(f):
        r["epd"] = abs(f) / fno
        r["fov"] = P.get("hfov")
    if (
        f
        and math.isfinite(f)
        and spots
        and ("f" in P and abs(P["f"] - f) < 0.01 * abs(P["f"]))
    ):
        epd = abs(f) / fno
        h = P.get("hfov") if l.stopfound and not r["assumed"] else None
        r["epd"] = epd
        sp = []
        ys = []
        for q in (0, 0.5, 0.75, 1.0) if h and h < 89 else (0,):
            o = l.field(q * (h or 0), epd)
            if q != 1 or "imgh" in P:
                # rays that miss or scatter: the slow search for the first crossing of steep aspheres
                w = None if o is None else o[1] if not q else o[1][:37]
                if any(l.A) and (
                    w is None or not np.isfinite(w).all() or np.std(w) > 0.002 * abs(f)
                ):
                    l.safe = True
                    o = l.field(q * (h or 0), epd)
                    l.safe = False
            if o is None:
                sp.append(float("nan"))
                ys.append(float("nan"))
                continue
            x, y = o[:2]
            if q:
                x, y = x[:37], y[:37]
            g = ~np.isnan(x)
            if g.mean() < 0.5:
                sp.append(float("nan"))
                ys.append(float("nan"))
                continue
            # allow vignetting at the edge: use the 80% nearest
            sp.append(
                float(
                    np.sqrt(
                        (
                            (x[g] - np.median(x[g])) ** 2 + (y[g] - np.mean(y[g])) ** 2
                        ).mean()
                    )
                )
            )
            ys.append(float(y[0]))
        r["sp"] = sp
        r["ys"] = ys
        r["spot"] = max(sp[:3]) / f if sp else 9
        r["fov"] = h
        if (
            "imgh" in P
            and h
            and len(ys) == 4
            and abs(abs(P.get("f", 0)) * math.tan(math.radians(min(h, 89))) - P["imgh"])
            > 0.012 * P["imgh"]
        ):
            C.append(("imgh", P["imgh"], abs(ys[3])))

    def ntol(q):
        x = repr(l.n[r["els"][q - 1]]).split(".")[1] if q - 1 < len(r["els"]) else "0000"
        return 0.55 * 10 ** -len(x) / (l.n[r["els"][q - 1]] - 1) if len(x) < 4 else 0

    # indices printed with two decimals leave the focal length open by up to 1 %
    q = [ntol(k + 1) for k in range(len(r["els"]))]
    rough = 0.8 * float(np.median(q)) if q and min(q) > 0.002 else 0
    good = [
        c
        for c in C
        if abs(c[2] - c[1])
        <= max(tol(c[1]), 5e-4 * abs(f) if c[0][:2] == "bf" and math.isfinite(f) else 0)
        * (1 if c[0][0:2] in ("f", "bf") else 2 if c[0].startswith("fe") else 5)
        + (
            abs(c[1]) * ntol(int(c[0][2:]))
            if c[0].startswith("fe") and c[0] != "fe"
            else abs(c[1]) * rough
            if c[0] == "f"
            else 0
        )
    ]
    bad = [c for c in C if c not in good]
    r["good"] = good
    r["bad"] = bad
    fok = any(c[0] == "f" for c in good)
    r["ok"] = fok
    return r
