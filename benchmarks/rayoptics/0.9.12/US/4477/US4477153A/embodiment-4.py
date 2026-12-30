"""Zoom lens, 11 elements, 20.5 to 34.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d22
    1: (22.22, 36.530466),
    2: (10.38, 43.14858),
    3: (1.12, 51.861385),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.19e-06, -1.23e-09, 1.87e-12, 1.66e-15),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (61.22, 2.1, 1.6968),  # 1
        (19.81, 9.03, None),
        (364.2, 3.49, 1.60311),
        (-102.73, 2.42, None),
        (-78.86, 2.42, 1.7725),  # 5
        (28.18, 4.99, None),
        (37.11, 3.62, 1.74),
        (645.86, d8, None),
        (49.21, 5.85, 1.7725),
        (-194.7, 2.0, None),  # 10
        (48.3, 5.85, 1.8061),
        (-50.01, 1.73, None),
        (-28.55, 3.56, 1.84666),
        (174.26, 1.32, None),
        (1143.68, 3.65, 1.51633),  # 15
        (-56.74, 1.42, None),
        (388.24, 1.7, 1.834),
        (31.03, 1.85, None),
        (-108.43, 2.44, 1.48749),
        (-23.81, 0.1, None),  # 20
        (270.05, 2.59, 1.48749),
        (-38.65, d22, None),  # 22
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
