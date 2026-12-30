"""Zoom lens, 15 elements, 1 to 14.61 mm, f/1.65 to 2.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25, d31
    1: (0.16, 7.03, 3.46, 0.71, 0.621243),
    2: (5.41, 1.78, 2.26, 1.91, 0.620954),
    3: (6.89, 0.3, 3.03, 1.14, 0.616203),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (1.42924, -0.00377394, 8.07351e-05, -4.17413e-05, 8.03871e-06),
    21: (10.2571, -0.00193447, -8.46904e-05, 2.46044e-05, -3.54895e-06),
    26: (0.207625, -0.000308758, 0.000100476, 1.13951e-05, -1.14348e-05),
}  # fmt: skip


def rows(d5, d13, d20, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (14.769, 0.3, 1.84666),  # 1
        (7.439, 0.99, 1.603112),
        (-75.427, 0.04, None),
        (6.741, 0.57, 1.696797),
        (17.783, d5, None),  # 5
        (6.595, 0.16, 1.882997),
        (1.63, 0.65, None),
        (-4.919, 0.14, 1.882997),
        (7.35, 0.11, None),
        (3.412, 0.58, 1.84666),  # 10
        (-4.519, 0.06, None),
        (-3.099, 0.14, 1.772499),
        (51.053, d13, None),
        (0.0, 0.55, None),
        (-5.958, 0.14, 1.772499),  # 15
        (4.45, 0.42, 1.84666),
        (67.055, 0.34, None),
        (6.761, 0.85, 1.583126),
        (-3.017, 0.17, 1.84666),
        (-4.923, d20, None),  # 20
        (10.622, 0.53, 1.51633),
        (-12.034, 0.03, None),
        (4.856, 0.18, 1.84666),
        (2.832, 0.92, 1.51633),
        (-11.264, d25, None),  # 25
        (-5.117, 0.35, 1.51633),
        (-4.79, 0.71, None),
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
