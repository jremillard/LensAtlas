"""Zoom lens, 14 elements, 1 to 15.43 mm, f/1.65 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d20, d31
    1: (0.16, 6.9, 2.99, 0.8456692),
    2: (5.31, 1.76, 1.95, 1.879581),
    3: (6.76, 0.31, 2.96, 0.8537518),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (1.71304, -0.00352919, 0.000132785, -7.87389e-05, 1.36494e-05),
    21: (9.97285, -0.00190572, -8.84882e-05, 3.08971e-05, -5.17678e-06),
}  # fmt: skip


def rows(d5, d13, d20, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (14.448, 0.3, 1.84666),  # 1
        (7.307, 0.99, 1.603112),
        (-68.744, 0.04, None),
        (6.579, 0.57, 1.696797),
        (17.338, d5, None),  # 5
        (7.309, 0.16, 1.882997),
        (1.622, 0.65, None),
        (-5.306, 0.14, 1.882997),
        (8.431, 0.11, None),
        (3.341, 0.58, 1.84666),  # 10
        (-5.076, 0.06, None),
        (-3.356, 0.14, 1.772499),
        (25.317, d13, None),
        (0.0, 0.57, None),
        (-5.556, 0.14, 1.772499),  # 15
        (4.91, 0.42, 1.84666),
        (-54.213, 0.55, None),
        (7.365, 0.85, 1.583126),
        (-3.269, 0.17, 1.84666),
        (-5.61, d20, None),  # 20
        (10.245, 0.53, 1.583126),
        (-11.43, 0.03, None),
        (4.85, 0.18, 1.84666),
        (2.832, 0.92, 1.48749),
        (-11.531, 0.35, None),  # 25
        (0.0, 0.35, 1.51633),
        (0.0, 0.71, None),
        (0.0, 0.24, 1.55),
        (0.0, 3.54, 1.58913),
        (0.0, 0.42, 1.52),  # 30
        (0.0, d31, None),  # 31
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
