"""Zoom lens, 8 elements, 6.61 to 31.75 mm, f/3.44 to 5.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d14, d16
    1: (0.527, 11.42, 5.432, 1.299),
    2: (3.535, 7.213, 6.126, 2.553),
    3: (7.604, 4.102, 6.915, 3.581),
    4: (10.327, 2.096, 7.896, 3.855),
    5: (11.47, 0.9, 12.236, 2.495),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.43788e-05, 4.33169e-08, -3.14573e-09, 3.63435e-11),
    4: (0.0, -3.7482e-05, 1.64482e-05, -5.4184e-07, 6.88617e-09),
    5: (-0.192, -0.000330754, 2.71844e-05, -1.30015e-06, 3.47164e-08),
    9: (0.281, -0.000627098, 6.31717e-05, -7.08095e-06, 1.82784e-06),
    10: (0.0, 0.00168212, 0.000168169, -2.07636e-05, 4.64627e-06),
    15: (1.426, 3.60839e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (21.131, 0.8, 1.84666),  # 1
        (16.243, 3.25, 1.497),
        (-31.28, d3, None),
        (-20.143, 0.8, 1.8061),
        (5.121, 1.027, None),  # 5
        (6.603, 1.762, 1.92286),
        (11.07, d7, None),
        (0.0, 0.1, None),
        (4.877, 1.91, 1.56384),
        (-28.445, 0.1, None),  # 10
        (10.231, 1.66, 1.883),
        (-7.561, 0.7, 1.69895),
        (3.556, 0.8, None),
        (0.0, d14, None),
        (11.784, 2.4, 1.51633),  # 15
        (-39.468, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.59, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
