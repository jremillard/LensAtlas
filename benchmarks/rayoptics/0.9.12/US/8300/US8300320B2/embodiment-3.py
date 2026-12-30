"""Zoom lens, 28 elements, 4.5 to 63 mm, f/1.9 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.23  # no value depends on it

POSITIONS = {  # d20, d29, d32, d53
    1: (0.46, 41.39, 11.7, 7.894876),
    2: (20.65, 18.44, 14.46, 7.893707),
    3: (32.39, 6.45, 14.71, 7.891989),
    4: (39.66, 2.8, 11.09, 7.888666),
    5: (44.52, 7.98, 1.05, 7.921385),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (122.038, -3.54481e-06, 2.53837e-06, -3.22306e-08, -2.87657e-10, 8.19704e-12, -2.0766e-13, 1.05404e-14, -1.0657e-16, -2.16883e-18, 1.95302e-20),
    10: (1.12003, 1.79526e-06, 6.8257e-07, 2.20761e-08, -4.51683e-10, -3.27504e-12, -4.4673e-13, -1.39904e-14, 1.04373e-15, -3.98888e-18, -2.19678e-19),
    13: (-4.342, -1.30503e-06, 5.59008e-07, -1.06332e-08, 2.64295e-10, 6.69351e-12, 4.16296e-13, -3.02532e-15, -3.84235e-16, -4.85728e-18, 2.89656e-19),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (497.51526, 2.5, 1.7725),  # 1
        (32.27954, 15.78408, None),
        (138.7175, 1.85, 1.696797),
        (58.36739, 12.82599, None),
        (-87.56249, 1.75, 1.696797),  # 5
        (375.57394, 0.15, None),
        (96.65776, 6.47622, 1.89676),
        (637.13293, 2.35982, None),
        (1379.19179, 7.39183, 1.603112),
        (-80.15564, 6.56755, None),  # 10
        (311.90237, 9.54009, 1.43875),
        (-62.54231, 1.65, 1.654115),
        (-141.39938, 0.15, None),
        (134.54394, 1.65, 1.84666),
        (62.60715, 12.19099, 1.43875),  # 15
        (-254.92568, 0.18, None),
        (183.47269, 11.765, 1.496999),
        (-74.13037, 0.18, None),
        (86.51621, 8.04895, 1.5924),
        (-396.25611, d20, None),  # 20
        (28.30878, 0.75, 1.882997),
        (13.90913, 3.41105, None),
        (98.04766, 0.75, 1.834),
        (24.67138, 4.29632, None),
        (-28.37169, 4.99624, 1.784723),  # 25
        (-10.36772, 0.8, 1.882997),
        (-68.61309, 0.13706, None),
        (49.02136, 2.48015, 1.592701),
        (-81.67015, d29, None),
        (-26.74395, 0.75, 1.740999),  # 30
        (51.62707, 2.2652, 1.808095),
        (-182.26268, d32, None),
        (0.0, 1.4, None),
        (542.88958, 3.08868, 1.72),
        (-60.67748, 0.15, None),  # 35
        (73.99391, 3.9077, 1.639999),
        (-96.76937, 0.22, None),
        (55.91255, 6.24462, 1.51633),
        (-41.37922, 1.0, 1.882997),
        (107.51631, 34.0, None),  # 40
        (71.70949, 5.19718, 1.567322),
        (-47.91739, 0.3, None),
        (-696.89119, 1.0, 1.882997),
        (21.68388, 6.16444, 1.51633),
        (-146.96232, 0.2, None),  # 45
        (34.21408, 7.74204, 1.51633),
        (-23.32121, 1.0, 1.882997),
        (82.17483, 0.87964, None),
        (45.55541, 6.21162, 1.51633),
        (-32.23135, 4.0, None),  # 50
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, d53, None),  # 53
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
