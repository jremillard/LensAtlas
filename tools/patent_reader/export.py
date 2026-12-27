"""Turn the readings into one JSON file for each patent."""

# ruff: noqa: E501, E731, E741

import collections
import json
import math
import re

from accept import judge
from headings import examples
from patent_text import text
from tables import INF


def fnum(x):
    if x is None:
        return None
    if math.isinf(x):
        return None
    return float(repr(float(f"{x:.12g}")))


def clean(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>|&[a-z#0-9]+;", " ", s or "")).strip()


def table_no(D):
    m = re.search(r"TABLE-US-(\d+)", D["tabs"][0])
    return int(m[1])


def dump(J):
    s = json.dumps(J, indent=1, ensure_ascii=False)
    return (
        re.sub(
            r'\{\n\s+"label"[^{}]*(?:\{[^{}]*\}[^{}]*)?\}',
            lambda m: re.sub(r"\s*\n\s*", " ", m[0]),
            s,
        )
        + "\n"
    )


def same_lens(c, n, t):
    """Two readings with the same key are the same lens printed in two patents."""
    return tuple(round(x, 7) for x in c), tuple(n), tuple(round(x, 3) for x in t)


def saved_key(design):
    first = lambda t: t[0] if isinstance(t, list) else t
    S = design["surfaces"]
    return same_lens(
        [1 / s["radius"] if s["radius"] else 0.0 for s in S],
        [s.get("index", 1.0) for s in S],
        [first(s["thickness"]) for s in S[:-1]],
    )


def export(R, seen, excluded):
    """``R`` holds (guid, number, assignee, design, result) for each lens table. ``seen`` maps
    the keys of lenses that are there already to their names, and ``excluded`` holds the
    (patent, number) pairs that Optiland turned down before.

    Returns the verdict rows (patent, number, verdict, reason) and the patents as dicts."""
    B = collections.defaultdict(list)
    rows = []
    patents = {}
    for g, i, a, D, r in sorted(R, key=lambda x: (x[0], x[1])):
        B[g].append((i, D, r))
    order = sorted(B, key=lambda g: int(re.search(r"\d+", g)[0]))
    for g in order:
        num = re.search(r"US-(\w+?)-", g)[1]
        d = None
        L = []
        for i, D, r in B[g]:
            v, ev, no = judge(r, D)
            if v == "accepted" and (num, i + 1) in excluded:
                v = "rejected"
                no = ["axis spot in Optiland"]
            if v != "accepted":
                rows.append([num, i + 1, v, "; ".join(no)])
                continue
            l = r["l"]
            cs = r.get("confs", [r])
            cs = [c for c in cs if "l" in c]
            key = same_lens(l.c, l.n, l.t[:-1])
            if key in seen:
                rows.append([num, i + 1, "duplicate", "same lens as US " + seen[key]])
                continue
            seen[key] = num + f" design {i + 1}"
            if d is None:
                d, d_text = text(g)
            h = D["tabs"][0][:600]
            line = "e" if re.search(r"\bn ?e\b|\bNe\b|\bne1\b", h) else "d"
            surf = []
            for j in range(l.N):
                s = {
                    "label": str(l.names[j]),
                    "radius": fnum(1 / l.c[j]) if l.c[j] else None,
                }
                T = [fnum(c["l"].t[j]) for c in cs]
                s["thickness"] = T[0] if all(t == T[0] for t in T) else T
                if l.n[j] != 1.0:
                    s["index"] = l.n[j]
                    s["abbe"] = l.v[j]
                if l.k[j]:
                    s["conic"] = fnum(l.k[j])
                A = {str(p): float(f"{x:.12g}") for p, x in sorted(l.A[j].items()) if x}
                if A:
                    s["asphere"] = A
                if j == l.stop and l.stopfound:
                    s["stop"] = True
                surf.append(s)
            conf = []
            nm = {
                "f": "focal_length",
                "bf": "back_focus",
                "bfg": "back_focus_with_cover_glass",
                "bfa": "back_focus_in_air",
                "imgh": "image_height",
            }
            for c in cs:
                P = {}
                calculated = {}
                for q, p, value in c["cmp"]:
                    quantity = nm.get(q) or "focal_length_element_" + q[2:]
                    P[quantity] = p
                    calculated[quantity] = float(value)
                e = {
                    "f_number": fnum(c["l"].fno_)
                    if hasattr(c["l"], "fno_")
                    else fnum(abs(c["f"]) / c["epd"])
                    if not c["assumed"]
                    else None,
                    "half_field_deg": c.get("fov")
                    if c["l"].stopfound and (c.get("fov") or 99) < 89
                    else None,
                }
                conf.append({**e, "printed": P, "calculated": calculated})
            ir = {}
            if sum(
                n > 2.2 or bool(v and v < 12) for n, v in zip(l.n, l.v) if n != 1.0
            ) * 2 > sum(n != 1.0 for n in l.n):
                m = re.search(r"(\d+(?:\.\d+)?) ?([μµu]m|nm|micron)", D["ptxt"])
                w = float(m[1]) * (1e-3 if m and m[2] == "nm" else 1) if m else 0
                if 0.7 < w < 20:
                    ir = {"wavelength_um": round(w, 6)}
                else:
                    ir = {
                        "wavelength_um": 10.0,
                        "wavelength_note": "assumed, the table does not give one",
                    }
            L.append(
                {
                    "design": i + 1,
                    "table": table_no(D),
                    "example": None,
                    **ir,
                    "line": line,
                    "object_distance": None if l.obj == INF else l.obj,
                    "image_distance": "printed" if l.hasimg else "paraxial focus",
                    "stop": l.stophow or "not given",
                    "conic_reading": "K" if r["km"] == "k" else "K = 1 + conic",
                    **(
                        {"asphere_reading": "blank cells placed for the sharpest focus"}
                        if D.get("blank", 0) > 1
                        else {}
                    ),
                    "surfaces": surf,
                    "positions": conf,
                }
            )
            rows.append([num, i + 1, "accepted", "; ".join(ev)])
        if L:
            names = examples(d_text, [x["table"] for x in L])
            for x, name in zip(L, names):
                x["example"] = name
            J = {
                "patent": "US " + num,
                "title": clean(d["inventionTitle"]),
                "assignee": clean((d["assigneeName"] or [""])[0]),
                "date": (d["datePublished"] or "")[:10],
                "url": f"https://patents.google.com/patent/{g.replace('-', '')}/en",
                "designs": L,
            }
            patents[num] = J
    return rows, patents
