"""Zoom lens, 9 elements, 7.15 to 20.57 mm, f/2.47 to 3.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d8, d16, d18, d20
    1: (0.6, 21.36, 5.18, 1.61, 1.998263),
    2: (1.69, 16.98, 5.59, 2.0, 2.001552),
    3: (5.84, 8.34, 6.53, 3.21, 2.003196),
    4: (11.9, 1.34, 9.26, 4.43, 2.002165),
    5: (13.46, 1.23, 9.9, 4.16, 2.00917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.17822, -0.00019118, -6.4554e-06, 9.5243e-08, -1.314e-09),
    17: (0.3911, -4.4984e-05, -3.4329e-07, 2.5514e-08, -4.5423e-10),
}  # fmt: skip


def rows(d2, d8, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (31.442, 3.7, 1.51633),  # 1
        (-593.987, d2, None),
        (46.83, 1.0, 1.834),
        (11.259, 3.53, None),
        (-96.58, 0.9, 1.744),  # 5
        (12.933, 1.47, None),
        (15.396, 2.8, 1.84666),
        (113.199, d8, None),
        (0.0, 0.9, None),
        (0.0, 1.2, None),  # 10
        (9.078, 2.6, 1.883),
        (471.004, 0.2, None),
        (10.79, 2.3, 1.7433),
        (-19.874, 0.9, 1.84666),
        (5.482, 1.2, None),  # 15
        (0.0, d16, None),
        (14.961, 2.1, 1.8061),
        (-176.17, d18, None),
        (0.0, 3.39, 1.51633),
        (0.0, d20, None),  # 20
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
