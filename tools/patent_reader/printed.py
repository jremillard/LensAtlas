"""Read the printed results and the variable distances of zoom lenses."""

# ruff: noqa: E501, E741

import re

from tables import norm

N = r"(-?\d+\.?\d*)"


def one(t):
    """published values of one design, from its tables"""
    t = norm(t).replace(" = ", "=").replace("= ", "=").replace(" =", "=")
    P = {}

    def f(key, *pats):
        for p in pats:
            m = re.search(p, t)
            if m:
                P[key] = float(m[1])
                return

    f(
        "fno",
        r"(?i)\bF(?:[-. ]?(?:no|number|#|/#|num))\.?(?: ?\([^)]*\))?[=: ]+(?:F/)?" + N,
        r"(?i)\bF[-/]?(?:#|no\.?|number)[=: ]*" + N,
        r"\bFN[Oo]\.?[=: ]+" + N,
        r"\bF/#[=: ]+" + N,
        r"\bFNO?[=:. ]+" + N,
    )
    f(
        "f",
        r"(?<![\w/*(+-])fd?[\'′]?(?: ?\(focal length\))?(?: ?[(\[]?mm[)\]]?)?[=: ]+"
        + N
        + r"(?! ?/)",
        r"(?i)\bEFL(?: ?\(?mm\)?)?[=: ]+" + N,
        r"(?i)(?:effective |system |total |entire )?\bfocal length(?: ?\(?f\)?)?(?: ?\(?mm\)?)?[=: ]+"
        + N,
        r"(?<![\w/])F[=: ]+(\d+\.\d+)(?= )",
    )
    f(
        "hfov",
        r"(?i)\bHFOV(?: ?[(\[]?(?:deg\.?|degrees?|°)[)\]]?)?[=: ]+" + N,
        r"(?i)\bhalf[ -](?:angle of view|field of view|field angle|FOV|view angle)(?: ?\([^)]*\))?[=: ]+"
        + N,
        r"(?i)semi[- ]FOV[=: (°)]+" + N,
        r"(?<!2)[ωw](?: ?[(\[]°[)\]])?[=: ]+" + N,
    )
    if "hfov" not in P:
        f(
            "fov",
            r"2 ?[ωw](?: ?[(\[]?(?:°|deg\.?)[)\]]?)?[=: ]+" + N,
            r"(?i)\b(?:D?FOV|angle of view|field of view|view angle)(?: ?[(\[]?(?:deg\.?|degrees?|°)[)\]]?)?[=: ]+"
            + N,
        )
        if "fov" in P:
            P["hfov"] = P["fov"] / 2
    f(
        "imgh",
        r"(?i)(?<![/\w])(?:Img ?H|image height|Y ?max|ImgHT?|IH|IMH|ih|Img|LIH|Y)\b(?: ?\(?mm\)?)?[=: ]+"
        + N,
    )
    f(
        "bf",
        r"\b(?:Bf|BF|BFL|bf|fB|Back focus|back focus|Back focal length|back focal length|Bf \(in air\)|fb)(?: ?\(mm\))?[=: ]+"
        + N,
    )
    f(
        "ttl",
        r"(?i)\b(?:TTL|TL|total (?:lens |track )?length|total length|overall length|total lens length)(?: ?\(?mm\)?)?[=: ]+"
        + N,
    )
    f("na", r"\bN\.? ?A\.?[=: ]+" + N)
    P["fi"] = {
        int(a): float(b)
        for a, b in re.findall(
            r"(?<![\w/|])f(\d{1,2})(?: ?\(?mm\)?)?[=: ]+" + N + r"(?! ?/)", t
        )
    }
    return P


def columns(t, nd):
    """tables with one column per embodiment"""
    t = re.sub(r" {2,}", " ", norm(t).replace("=", " "))
    out = [{"fi": {}} for _ in range(nd)]
    num = r"(-?\d+\.?\d*)°?"
    names = {
        "f": r"(?:f|EFL|F|focal length)(?: ?\(?mm\)?)?",
        "fno": r"(?:F ?[Nn][Oo]\.?|F-?number|F/#|FNO|F#|Fno\.?)",
        "hfov": r"(?:HFOV|ω|Half FOV)(?: ?[(\[]?(?:deg\.?|°)[)\]]?)?",
        "fov": r"(?:FOV|2ω)(?: ?[(\[]?(?:deg\.?|°)[)\]]?)?",
        "imgh": r"(?:ImgH|IH|Image height|Y)(?: ?\(?mm\)?)?",
        "ttl": r"(?:TTL|TL)(?: ?\(?mm\)?)?",
        "bf": r"(?:BF|BFL|Bf|fB)(?: ?\(?mm\)?)?",
    }

    def get(p):
        m = re.search(
            r"(?<![\w/|*(+-])" + p + r"((?: " + num + r"){" + str(nd) + r"})(?= |$)", t
        )
        return [float(x.rstrip("°")) for x in m[1].split()] if m else None

    for k, p in names.items():
        v = get(p)
        if v:
            for o, x in zip(out, v):
                o[k] = x
    for i in range(1, 13):
        v = get(f"f{i}" + r"(?: ?\(?mm\)?)?")
        if v:
            for o, x in zip(out, v):
                o["fi"][i] = x
    for o in out:
        if "fov" in o and "hfov" not in o:
            o["hfov"] = o["fov"] / 2
    return out


def multi(t, nc):
    """values for each zoom position"""
    t = re.sub(r" {2,}", " ", norm(t).replace("=", " ").replace(":", " "))
    P = {}
    num = r"-?\d+\.?\d*°?"
    for k, ps in {
        "f": [
            r"(?i:focal length)(?: ?\(?mm\)?)?(?: f)?",
            r"f(?: ?\(?mm\)?)?(?:\')?",
            r"F(?!\w)",
        ],
        "fno": [r"(?i:F ?-?(?:no\.?|number|#))", r"FNO\.?", r"F/#"],
        "hfov": [
            r"(?i:half[ -](?:angle of view|field angle|view angle)|angle of view)(?: ?[(\[][^)\]]*[)\]])?",
            r"(?<!2)[ωw](?: ?[(\[]?°[)\]]?)?",
        ],
        "fov": [
            r"2 ?[ωw](?: ?[(\[]?(?:°|deg\.?)[)\]]?)?",
            r"(?i:FOV|full angle of view)(?: ?[(\[]?(?:°|deg\.?)[)\]]?)?",
        ],
        "imgh": [r"(?i:image height|image forming height)", r"Y"],
        "bf": [r"(?:BF|Bf|bf|fB|FB)(?: ?\(?mm\)?)?", r"(?i:back focus)"],
        "ttl": [
            r"(?i:total lens length|lens total length|overall length|TL|TTL|total length)"
        ],
    }.items():
        for p in ps:
            m = re.search(
                r"(?<![\w/|*(+-])" + p + r"((?: " + num + r"){" + str(nc) + r"})(?= |$)",
                t,
            )
            if m and (k != "f" or all("." in x for x in m[1].split())):
                P[k] = [float(x.rstrip("°")) for x in m[1].split()]
                break
    if "fov" in P and "hfov" not in P:
        P["hfov"] = [x / 2 for x in P["fov"]]
    return P


def variables(t, keys, which=-1):
    # the lens table itself: "(d9) 10 52.267 ..."
    t = re.sub(
        r"\([dD](\d+)\)(?=\s+\*?(\d+)\s)",
        lambda m: " " if int(m[2]) == int(m[1]) + 1 else m[0],
        t,
    )
    t = re.sub(
        r" {2,}",
        " ",
        norm(re.sub(r"\b([dD]\d+)\s*=\s*(?=[\d∞.])", r"\1 ", t)).replace("=", " "),
    )
    V = {}
    for kn in keys:
        c = re.findall(
            r"(?<![\w])(?:DD|Dd|D|d|Di|di|S|s|t|T) ?[\[(]? ?"
            + str(kn)
            + r" ?[\])]?(?: ?[\[(]mm[\])])?((?: (?:-?\d+\.?\d*|∞|(?i:infinity)))+)(?= |$)",
            t,
        )
        c = [
            [float(x) if x[0] in "-0123456789" else float("inf") for x in y.split()]
            for y in c
        ]
        c = [y for y in c if len(y) >= 2]
        if c:
            V[kn] = c[which]
    if len(V) < len(keys) and 0 not in keys:
        # intervals named in their own order: DA DB DC, or D1 D2 D3
        for pat in (r"(?<![\w])[dD]([A-H])", r"(?<![\w])(?:DD|D|d|T|t)(\d)(?!\d)"):
            c = re.findall(
                pat + r" ?(?:[\[(]mm[\])])?((?: (?:-?\d+\.?\d*|∞))+)(?= |$)", t
            )
            W = {}
            for a, y in c:
                y = [float(x) if x != "∞" else float("inf") for x in y.split()]
                if len(y) >= 2 and (a not in W or which == -1):
                    W[a] = y
            W = {a: y for a, y in W.items() if y[0] != float("inf") and a != "0"}
            if len(W) == len(keys):
                V = dict(zip(sorted(keys), [W[a] for a in sorted(W)]))
                break
    return V
