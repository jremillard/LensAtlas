"""Zoom lens, 10 elements, 1 to 9.53 mm, f/2.05 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.18, 2.86, 0.87, 0.53, 0.322751),
    2: (1.84, 1.2, 0.23, 1.17, 0.322922),
    3: (2.81, 0.23, 0.72, 0.68, 0.325467),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.040712, -0.010583, -0.0037825),
    17: (0.0, 0.034487, -0.023943, -0.010809),
    19: (0.0, 0.03236, 0.41248, -0.72591),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (11.7609, 0.1667, 1.80518),  # 1
        (3.465, 0.7, 1.51633),
        (-11.923, 0.025, None),
        (3.3579, 0.4833, 1.804),
        (16.7964, d5, None),  # 5
        (-20.0341, 0.0833, 1.883),
        (0.9854, 0.325, None),
        (-1.3991, 0.0833, 1.51633),
        (1.2929, 0.3333, 1.80518),
        (-29.4646, d10, None),  # 10
        (0.0, 0.17, None),
        (1.4549, 0.5, 1.60311),
        (-2002.8352, d13, None),
        (2.411, 0.0833, 1.84666),
        (1.0944, 0.0417, None),  # 15
        (1.1801, 0.5167, 1.6228),
        (-3.9983, d17, None),
        (-13.3299, 0.0833, 1.78472),
        (4.2377, 0.5, None),
        (0.0, 0.9333, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
