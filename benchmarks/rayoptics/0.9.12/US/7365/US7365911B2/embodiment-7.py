"""Zoom lens, 11 elements, 6.41 to 30.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20, d22, d26
    1: (0.6, 10.51, 7.021, 6.601, 2.5, 0.620471),
    2: (5.771, 5.34, 3.873, 7.359, 4.891, 0.613308),
    3: (9.71, 1.4, 0.7, 1.5, 13.922, 0.645098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -0.00017365, -4.2916e-06, 7.8475e-07, -4.8037e-08),
    20: (0.0, 0.00099658, 3.396e-05, -6.7027e-07, 1.3059e-07),
    21: (0.0, -0.0003032, -7.3575e-06, 8.4197e-07, -6.1989e-08),
    22: (0.0, -0.00035409, 7.7622e-07, 3.9783e-07, -7.9665e-08),
}  # fmt: skip


def rows(d8, d13, d16, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (79.843, 0.6, 1.84666),  # 1
        (16.202, 2.18, None),
        (0.0, 12.22, 1.84666),
        (0.0, 0.2, None),
        (32.823, 2.08, 1.497),  # 5
        (-23.648, 0.2, None),
        (16.68, 1.52, 1.65844),
        (158.882, d8, None),
        (-66.087, 0.5, 1.804),
        (9.411, 0.96, None),  # 10
        (-28.014, 0.5, 1.7725),
        (7.334, 1.33, 1.92286),
        (27.616, d13, None),
        (0.0, 0.6, None),
        (8.85, 1.09, 1.58913),  # 15
        (20.861, d16, None),
        (6.335, 1.29, 1.497),
        (9.86, 2.43, 1.84666),
        (4.597, 2.85, 1.58913),
        (71.896, d20, None),  # 20
        (11.242, 1.23, 1.607),
        (8.199, d22, None),
        (0.0, 1.48, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
