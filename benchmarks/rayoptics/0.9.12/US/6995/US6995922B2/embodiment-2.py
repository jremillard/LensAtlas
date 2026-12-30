"""Zoom lens, 9 elements, 4.0344 to 8.3533 mm, f/2.8 to 3.8306. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d22
    1: (0.99719, 6.97252, 6.91832, 1.21486, 1.19324, 1.0),
    2: (4.01082, 3.93783, 4.46197, 3.69164, 1.19324, 1.0),
    3: (6.67024, 1.30078, 1.3029, 6.82927, 1.19324, 1.0),
    4: (2.6429, 5.32414, 5.90161, 2.2333, 1.19324, 1.0),
    5: (5.32446, 2.62999, 2.90629, 5.23953, 1.19324, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0013617, -1.7282e-05, 2.6915e-07),
    3: (0.0, -0.00061114, 3.0939e-06, -2.4794e-08),
    5: (0.0, 0.0016829, -2.0954e-05, -1.3539e-07),
    6: (0.0, 0.0009035, 2.7458e-05, -2.1856e-06),
    10: (0.0, -0.00032035, -3.346e-06, -2.5697e-07),
    11: (0.0, -2.0533e-05, -5.3567e-06, -1.4764e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-7.3483, 8.129, 1.84666),  # 1
        (0.0, 0.15, None),
        (9.0396, 2.5, 1.81474),
        (-32.8233, d4, None),
        (-8.1045, 0.8, 1.7432),  # 5
        (8.4127, 0.6, None),
        (12.7546, 1.6, 1.84666),
        (-106.7028, d8, None),
        (0.0, d9, None),
        (8.9754, 4.0024, 1.6935),  # 10
        (-15.1557, 0.15, None),
        (7.5875, 2.1316, 1.56384),
        (-20.3311, 0.7, 1.84666),
        (4.9874, d14, None),
        (11.2264, 1.8, 1.48749),  # 15
        (-65.9576, d16, None),
        (9.5328, 1.6, 1.68893),
        (21.6839, 0.7, None),
        (0.0, 1.4, 1.51633),
        (0.0, 0.6, None),  # 20
        (0.0, 0.6, 1.51633),
        (0.0, d22, None),  # 22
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
