"""Zoom lens, 23 elements, 7.88 to 152.867 mm, f/1.85 to 2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.39  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.092, 0.583, 69.382, 9.493, 32.194),
    2: (46.528, 2.767, 8.454, 13.248, 41.747),
    3: (62.913, 0.325, 3.121, 3.351, 43.034),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, -2.5564592e-07, 8.7625592e-10, -2.4663767e-12, 4.058642e-15, -4.1707923e-18, 2.7033116e-21, -1.0726694e-24, 2.3760476e-28, -2.2476006e-32),
    11: (0.0, 6.7326409e-08, -5.1505298e-10, 1.3427831e-12, -1.9062463e-15, 1.3262432e-18, -1.1180753e-22, -4.8024125e-25, 3.0871768e-28, -6.2373913e-32),
    13: (0.0, 3.4981553e-06, -6.9508793e-08, 1.7566819e-09, -2.994507e-11, 3.3148926e-13, -2.3371986e-15, 1.0067924e-17, -2.4103735e-20, 2.4554358e-23),
    25: (0.0, 2.308277e-06, -1.748176e-07, 7.3522756e-09, -1.8542504e-10, 2.9312755e-12, -2.9321338e-14, 1.8038353e-16, -6.2324869e-19, 9.2617319e-22),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-221.32714, 2.0, 1.8061),  # 1
        (167.46923, 4.112, None),
        (255.65874, 13.37, 1.437),
        (-158.00487, 0.12, None),
        (2982.92764, 6.764, 1.43387),  # 5
        (-204.05083, 9.657, None),
        (109.0686, 5.753, 1.43387),
        (218.65393, 0.12, None),
        (118.15584, 13.856, 1.43387),
        (-188.82046, 0.212, None),  # 10
        (74.66825, 4.295, 1.804),
        (118.02937, d12, None),
        (163.20635, 0.8, 2.001),
        (19.42359, 5.112, None),
        (-78.6826, 0.8, 1.90043),  # 15
        (65.77577, 1.327, None),
        (-330.23329, 7.04, 1.89286),
        (-14.72362, 1.0, 1.90043),
        (-2158.87394, d19, None),
        (50.04896, 4.292, 1.60342),  # 20
        (-42.92221, 1.0, 1.67044),
        (-116.23916, d22, None),
        (-28.79905, 1.033, 1.78123),
        (41.15892, 3.131, 1.89286),
        (-623.57369, d25, None),  # 25
        (0.0, 2.14, None),
        (9382.96068, 4.13, 1.91082),
        (-46.27122, 2.26, None),
        (74.40125, 7.068, 1.53028),
        (-35.56938, 1.009, 2.0),  # 30
        (-123.93052, d31, None),
        (357.10727, 4.452, 1.54512),
        (-44.82436, 0.12, None),
        (61.39706, 5.184, 1.54161),
        (-45.61676, 0.8, 1.95375),  # 35
        (50.12688, 0.831, None),
        (64.31314, 6.279, 1.62873),
        (-28.10177, 0.838, 1.91082),
        (-148.59148, 1.235, None),
        (89.78181, 9.652, 1.75364),  # 40
        (-68.31992, 0.3, None),
        (0.0, 1.32, 1.51633),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 11.02, None),  # 45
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
print(json.dumps(out))
