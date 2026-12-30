"""Zoom lens, 12 elements, 5.07 to 25.39 mm, f/3.57 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19, d22, d24
    1: (0.62, 9.57, 5.28, 1.2, 1.5, 6.39),
    2: (5.96, 4.22, 2.89, 3.59, 2.97, 4.94),
    3: (9.7, 0.5, 2.0, 4.46, 7.33, 0.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.40535e-05, 3.26252e-09, -1.7881e-08, 3.53604e-10),
    6: (0.0, 2.30715e-06, 5.89656e-08, -2.10203e-08, 3.56766e-10),
    13: (0.0, -0.000336249, 7.37961e-06, -5.03569e-07, 0.0),
    14: (0.0, 0.000755392, 4.14745e-05, -7.71406e-07, 1.34142e-07),
    15: (0.0, 0.00116498, 4.46239e-05, 4.42626e-07, 2.14083e-07),
    23: (0.0, 9.85556e-05, 7.62351e-06, -1.3805e-07, -2.22912e-08),
    24: (0.0, 0.000232658, 1.72768e-06, -6.21917e-07, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d19, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (-171.414, 0.8, 2.00069),  # 1
        (12.36, 2.03, None),
        (0.0, 11.0, 1.84666),
        (0.0, 0.2, None),
        (42.941, 2.48, 1.58913),  # 5
        (-17.599, 0.1, None),
        (15.973, 2.27, 1.603),
        (-66.903, d8, None),
        (-32.405, 0.5, 1.883),
        (10.584, 0.49, None),  # 10
        (49.067, 1.78, 1.92286),
        (-9.718, 0.5, 1.864),
        (12.985, d13, None),
        (9.986, 1.7, 1.77377),
        (93.032, 0.9, None),  # 15
        (0.0, d16, None),
        (17.478, 2.38, 1.7725),
        (-7.749, 0.5, 1.84666),
        (-20.309, d19, None),
        (12.463, 1.9, 1.618),  # 20
        (-11.992, 0.48, 1.90366),
        (5.758, d22, None),
        (94.554, 2.53, 1.58913),
        (-8.121, d24, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.39, None),  # 28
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
