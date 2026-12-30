"""Zoom lens, 6 elements, 10 to 40 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d6, d8, d13
    1: (3.024, 7.992, 23.402, 25.838882),
    2: (19.876, 7.252, 7.291, 25.838801),
    3: (30.578, 3.302, 0.539, 25.838788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -9.4663e-05, 2.8317e-07, -2.8664e-10, -9.6758e-11),
    11: (0.0, 0.0, 0.0, 8.9389e-08, -2.3646e-09),
    13: (0.0, 0.00023731, 1.2365e-06, -5.5734e-10, 5.4788e-10),
}  # fmt: skip


def rows(d4, d6, d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (36.241, 2.0, 1.80518),  # 1
        (23.3432, 2.2666, None),
        (25.9015, 9.7002, 1.60729),
        (-104.5797, d4, None),
        (-20.3714, 0.6877, 1.863),  # 5
        (16.718, d6, None),
        (-38.474, 2.3071, 1.84666),
        (-17.0188, d8, None),
        (0.0, 9.3104, None),
        (-7.4873, 0.7766, 1.84666),  # 10
        (-14.0521, 0.5499, None),
        (29.33, 4.2147, 1.60311),
        (-8.6399, d13, None),  # 13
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
