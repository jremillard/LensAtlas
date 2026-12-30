"""Projection zoom lens, 60 degrees half field, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.38  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d9, d12, d14, d18, d34
    1: (10900.0, 17.061, 22.218, 1.811, 3.716, 12.0, 4.529, 15.412),
    2: (10900.0, 14.0, 22.351, 2.483, 3.068, 16.983, 2.45, 15.412),
    3: (1450.0, 17.394, 22.491, 1.205, 3.716, 12.0, 4.529, 15.412),
    4: (1450.0, 14.648, 22.459, 1.727, 3.068, 16.983, 2.45, 15.412),
    5: (1000.0, 17.608, 22.54, 0.942, 3.716, 12.0, 4.529, 15.412),
    6: (1000.0, 14.95, 22.512, 1.372, 3.068, 16.983, 2.45, 15.412),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-10.576, 0.000262422, -2.02997e-06, 9.01284e-08, -4.06408e-09, 6.82185e-11, -1.31834e-12, 3.81371e-14, -1.74852e-16, -1.68475e-17, 3.88227e-19, -3.41524e-21, 1.12637e-23, 0.0, 0.0),
    2: (-100.0, 0.000203518, 7.52369e-06, -5.92772e-08, -2.39437e-09, -7.40732e-11, 4.30787e-12, -1.5673e-13, 4.092e-15, -5.09492e-17, 2.11899e-19, 2.93682e-23, 2.88167e-24, 0.0, 0.0),
    19: (0.0, 0.0, -8.91805e-05, 0.0, 3.87821e-07, 0.0, -1.13227e-09, 0.0, 1.07229e-13, 0.0, 7.40469e-15, 0.0, 5.04824e-27, 0.0, 1.95009e-30),
    20: (-12.934, 0.0, -3.83441e-05, 0.0, 2.88935e-07, 0.0, -1.06878e-09, 0.0, 2.08521e-12, 0.0, -1.03343e-15, 0.0, -5.15036e-21, 0.0, 1.8962e-30),
}  # fmt: skip


def rows(d4, d6, d9, d12, d14, d18, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (-31.575, 5.0, 1.53116),  # 1
        (-71.341, 23.233, None),
        (91.093, 3.0, 1.83481),
        (25.642, d4, None),
        (864.103, 2.0, 1.83481),  # 5
        (26.021, d6, None),
        (270.672, 1.6, 1.755),
        (20.86, 9.5, 1.72825),
        (-71.441, d9, None),
        (100.984, 8.4, 1.80809),  # 10
        (-23.648, 1.5, 1.98612),
        (78.872, d12, None),
        (90.148, 8.5, 1.6727),
        (-33.75, d14, None),
        (0.0, 0.629, None),  # 15
        (-117.596, 1.2, 1.90043),
        (21.441, 4.313, 1.86966),
        (310.198, d18, None),
        (0.0, 2.0, 1.58913),
        (33.58, 0.1, None),  # 20
        (28.329, 9.109, 1.72825),
        (-25.0, 2.0, 1.90043),
        (26.544, 9.231, 1.48749),
        (-31.269, 0.1, None),
        (-152.343, 1.2, 2.00069),  # 25
        (41.801, 8.6, 1.48749),
        (-36.006, 0.2, None),
        (87.217, 1.2, 2.001),
        (37.711, 8.261, 1.497),
        (-80.531, 0.2, None),  # 30
        (74.7, 11.0, 1.497),
        (-34.857, 2.0, None),
        (0.0, 39.6, 1.5168),
        (0.0, d34, None),  # 34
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
