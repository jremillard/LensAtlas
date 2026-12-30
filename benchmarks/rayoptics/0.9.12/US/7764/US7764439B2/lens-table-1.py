"""Zoom lens, 8 elements, 6.81 to 32.71 mm, f/3.28 to 5.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d13, d15
    1: (0.52, 11.86, 1.04, 2.56),
    2: (3.33, 7.91, 1.79, 3.39),
    3: (6.33, 4.54, 3.23, 4.06),
    4: (8.82, 3.15, 5.17, 3.11),
    5: (10.18, 1.2, 8.53, 2.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.49833e-05, 3.98834e-08, -1.82376e-09, 6.97442e-12),
    4: (0.0, -0.000679627, 3.88489e-05, -9.82633e-07, 9.67102e-09),
    5: (-0.189, -0.00120535, -5.1887e-06, 2.25356e-06, -1.29403e-07),
    11: (0.0, 0.00536678, 0.000409335, 4.72834e-05, 7.84408e-06),
    13: (0.0, -0.00053608, -0.000227156, 2.87891e-05, -3.15985e-06),
    14: (-2.346, 0.00045887, -5.48752e-06, 1.83974e-07, -1.85925e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (17.223, 0.9, 1.84666),  # 1
        (14.176, 3.3, 1.497),
        (-35.953, d3, None),
        (-38.557, 0.9, 1.8061),
        (4.58, 1.29, None),  # 5
        (7.019, 1.84, 1.92286),
        (12.526, d7, None),
        (0.0, 0.1, None),
        (4.493, 4.3, 1.7775),
        (-4.86, 1.0, 1.85147),  # 10
        (10.916, 0.92, None),
        (20.071, 1.2, 1.883),
        (7.295, d13, None),
        (9.191, 2.4, 1.60696),
        (-71.206, d15, None),  # 15
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.59, None),  # 19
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
