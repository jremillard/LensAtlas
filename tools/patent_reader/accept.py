"""Acceptance rule: printed focal length reproduced, plus independent evidence, plus rays that focus."""

# ruff: noqa: E501, E741


def judge(r, D):
    """-> (verdict, evidence list, reasons)"""
    if "l" not in r:
        return "unread", [], [r.get("why", "")[:12]]
    if not any(c[0] == "f" for c in r["cmp"]):
        return "unread", [], ["no printed focal length"]
    if not r["ok"]:
        return "rejected", [], ["focal length"]
    ev = []
    no = []
    cs = r.get("confs", [r])
    f = abs(r["f"])
    g = [c[0] for c in r["good"]]
    b = [c[0] for c in r["bad"]]
    if g.count("f") > 1:
        ev.append("zoom")
    if b.count("f"):
        no.append("zoom focal length")
    fe = sum(x.startswith("fe") for x in g)
    fb = sum(x.startswith("fe") for x in b)
    if fe:
        ev.append("elements")
    if fe + fb >= 3 and fb > fe:
        no.append("element focal lengths")
    if any(x.startswith("bf") for x in g):
        ev.append("back focus")
    if "imgh" in g:
        ev.append("image height")
    if r["l"].hasimg:
        d = max(abs(c["defoc"]) for c in cs if "defoc" in c)
        if d < 0.004 * f + 0.02:
            ev.append("image plane")
        elif d > 0.03 * f + 0.05:
            no.append("image plane")
    sp = r.get("confs", [r])[0].get("sp", [])
    if sp:
        if not sp[0] == sp[0] or sp[0] > 0.004 * f:
            no.append("axis spot")
        elif len(sp) >= 3 and all(x == x and x < 0.01 * f for x in sp[:3]):
            ev.append("field spots")
        else:
            if len(sp) >= 3:
                no.append("field spots")
            elif D["asph"] and not r.get("assumed"):
                ev.append("axis spot")
    elif D["asph"]:
        no.append("no aperture to test aspheres")
    if D.get("terms_missing"):
        no.append("aspheric terms not found")
    if not ev:
        no.append("no second value")
    return ("rejected" if no else "accepted"), ev, no
