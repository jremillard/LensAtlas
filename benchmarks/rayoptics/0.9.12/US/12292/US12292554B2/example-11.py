"""Zoom lens, 18 elements, 15.502 to 213.041 mm, f/2.48 to 3.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.78  # no value depends on it

POSITIONS = {  # object distance, d6, d8, d15, d26, d31
    1: (1e10, 1.574, 1.972, 88.86, 24.719, 3.339),
    2: (1e10, 17.742, 70.864, 3.8, 22.663, 5.395),
    3: (1585.769, 17.742, 70.864, 3.8, 8.747, 19.311),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    30: (0.0, -5.6082781e-07, -1.9094403e-08, -1.0883291e-09, 4.2207379e-11, 1.591527e-12, -9.246129e-14, -1.5190569e-15, 5.4183063e-18, -3.4618899e-18, 6.8563459e-20, -1.5137542e-20, -6.5855435e-23, -2.0611413e-23, 2.1387198e-25, 6.9616598e-26, -3.9793937e-27, -7.3787693e-29),
    31: (0.0, 3.217078e-07, -1.8152211e-08, -1.0033448e-09, 4.0829899e-11, -3.3164821e-13, 5.6892771e-14, -3.2913293e-15, -1.1136771e-16, 6.6041803e-18, -3.8729244e-19, -1.1729343e-20, -3.1498378e-22, -4.4314395e-24, -7.7903337e-25, -1.4888967e-26, 1.8149285e-27, 1.0400922e-29),
}  # fmt: skip


def rows(d6, d8, d15, d26, d31):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (192.48221, 3.0, 1.90933),  # 1
        (98.87437, 1.682, None),
        (98.87437, 10.461, 1.43875),
        (1053.37081, 0.2, None),
        (169.42826, 6.917, 1.74606),  # 5
        (713.67134, d6, None),
        (73.77769, 7.751, 1.55032),
        (365.56233, d8, None),
        (212.89287, 1.998, 1.93797),
        (22.48503, 12.628, None),  # 10
        (-103.22504, 5.214, 1.94595),
        (-31.52506, 1.631, 1.90043),
        (66.96822, 0.294, None),
        (42.67536, 4.663, 1.79128),
        (292.93586, d15, None),  # 15
        (0.0, 9.891, None),
        (76.31301, 4.568, 1.85),
        (-106.90353, 2.038, None),
        (-46.89961, 3.215, 1.73119),
        (49.23181, 4.776, None),  # 20
        (133.23155, 8.432, 1.52414),
        (-80.70562, 0.495, None),
        (86.63734, 6.905, 1.53551),
        (-44.61622, 1.324, None),
        (-128.38908, 5.262, 1.78573),  # 25
        (75.35967, d26, None),
        (223.8028, 8.624, 1.52414),
        (-35.23632, 1.41, 1.84558),
        (-75.73342, 0.572, None),
        (87.55517, 7.75, 1.58313),  # 30
        (-70.6777, d31, None),
        (-65.35292, 3.749, 1.7973),
        (74.96734, 8.251, 1.55491),
        (-47.89564, 0.2, None),
        (0.0, 1.0, 1.51633),  # 35
        (0.0, 10.0, None),
        (0.0, 63.0, 1.60863),
        (0.0, 8.5, 1.51633),
        (0.0, 15.804, None),  # 39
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
