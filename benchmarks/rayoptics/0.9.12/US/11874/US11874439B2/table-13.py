"""Wide-angle lens, 7 elements, 1.29 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-32.6466, 0.07496, -0.0402, 0.015347, -0.00403, 0.000726, -8.9e-05, 7.02e-06, -3.3e-07, 6.75e-09),
    2: (7.6507, 0.2675, -0.22177, 0.10496, 0.001216, -0.01688, 0.007573, -0.0091, 0.005586, -0.00107),
    3: (-99.0, 0.02246, -0.11915, 0.36142, -0.59214, 0.56608, -0.33065, 0.11705, -0.02318, 0.001974),
    4: (70.7242, -0.11733, 1.1726, -4.8075, 11.191, -15.92, 14.075, -7.5541, 2.2514, -0.28568),
    5: (1.499, -0.07802, 1.2473, -5.1229, 12.885, -28.677, 70.78, -130.99, 131.87, -53.805),
    6: (5.5702, 0.17491, 0.091409, 4.5086, -54.352, 341.22, -1075.8, 1539.6, -290.01, -990.84),
    8: (-0.5472, 0.087236, -0.91246, 14.498, -137.17, 789.18, -2833.5, 6204.2, -7586.2, 3969.0),
    9: (1.1963, -0.35576, 0.47921, 2.8087, -36.866, 176.78, -502.16, 880.78, -862.59, 354.32),
    10: (10.6403, -0.96647, 1.8037, -1.1396, -22.756, 144.79, -506.86, 1042.7, -1120.3, 480.77),
    11: (-31.061, -0.52996, 0.95404, -0.3993, -3.7896, 12.436, -19.491, 17.44, -8.5158, 1.7749),
    12: (-70.7281, -0.30562, 0.65314, -0.31448, -3.0216, 10.746, -17.289, 15.148, -7.0048, 1.3353),
    13: (-0.1269, -0.45459, 1.8403, -4.6205, 8.5449, -11.058, 9.4939, -5.0071, 1.4478, -0.17484),
    14: (-3.0283, -0.33573, 0.068559, -0.19547, 0.62994, -0.81713, 0.52842, -0.18175, 0.031956, -0.00227),
    15: (-2.0271, -0.33811, 0.20802, -0.056, -0.0075, 0.009004, -0.00207, 8.78e-05, 2.72e-05, -2.8e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.905, 0.9869, 1.54),  # 1
    (4.5912, 0.7462, None),
    (80.0, 0.8604, 1.65),
    (12.0396, 0.028, None),
    (1.4989, 0.4385, 1.65),  # 5
    (2.2001, 0.2448, None),
    (0.0, 0.0555, None),
    (2.3401, 0.6206, 1.55),
    (-1.6644, 0.1459, None),
    (-3.6466, 0.2914, 1.67),  # 10
    (1.9545, 0.0129, None),
    (3.2508, 0.8911, 1.55),
    (-1.4098, 0.3828, None),
    (0.67, 0.2963, 1.54),
    (0.58, 0.4667, None),  # 15
    (0.0, 0.3, 1.52),
    (0.0, 0.15, None),  # 17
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
