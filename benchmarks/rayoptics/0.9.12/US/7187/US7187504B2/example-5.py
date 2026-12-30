"""Zoom lens, 13 elements, 1 to 19.51 mm, f/1.65 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d26
    1: (0.15, 6.68, 0.86, 1.17, 0.546859),
    2: (5.55, 1.07, 2.03, 0.21, 0.520091),
    3: (6.57, 0.19, 0.29, 1.8, 0.539447),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (1.78667, -0.00539312, -0.00127489, 0.000832487, 9.08016e-06, -8.06772e-05),
    14: (0.604054, 0.00339022, -0.000127568, 0.000319784, 4.9884e-05, -6.39042e-05),
    24: (-7.00958, -0.0851094, 0.0484721, 0.0498282, -0.132411, 0.0647299),
}  # fmt: skip


def rows(d6, d12, d18, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (10.396, 0.29, 1.84666),  # 1
        (6.685, 0.12, None),
        (8.354, 0.8, 1.43387),
        (-44.119, 0.05, None),
        (5.481, 0.83, 1.603112),  # 5
        (33.961, d6, None),
        (15.602, 0.15, 1.882997),
        (1.494, 0.53, None),
        (-2.164, 0.15, 1.804),
        (7.953, 0.21, None),  # 10
        (6.163, 0.49, 1.84666),
        (-4.992, d12, None),
        (6.038, 0.72, 1.696797),
        (-5.632, 0.24, None),
        (0.0, 0.49, None),  # 15
        (27.735, 0.17, 1.846659),
        (2.6, 0.8, 1.696797),
        (-3.992, d18, None),
        (-3.928, 0.15, 1.603112),
        (1.292, 0.49, 1.84666),  # 20
        (2.111, d21, None),
        (2.383, 0.15, 1.84666),
        (1.152, 1.19, 1.583126),
        (-1.961, 0.24, None),
        (0.0, 0.9, 1.51633),  # 25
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
