"""Zoom lens, 18 elements, 8.297 to 231.26 mm, f/1.97 to 3.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.41  # no value depends on it

POSITIONS = {  # object distance, d8, d10, d17, d26, d31
    1: (1e10, 1.2, 13.63, 64.014, 26.087, 5.546),
    2: (1e10, 63.222, 12.039, 3.582, 30.033, 1.6),
    3: (1159.747, 63.222, 12.039, 3.582, 9.553, 22.08),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    30: (1.1145907, 2.8679714e-06, -9.9354539e-06, -2.9828074e-07, 1.6562631e-08, -3.0475176e-09, 3.1137152e-10, -5.2054796e-12, -1.0801801e-12, -9.1341561e-14, 6.4852724e-16, 3.8886727e-16, -5.7486312e-17, 2.9063359e-18, -3.1334846e-19, -3.1367935e-21, 5.471962e-21, 1.8111697e-22, -4.0907977e-23),
    31: (-0.13185603, 3.090593e-06, 7.533402e-06, -1.0562405e-07, -1.7834517e-08, -3.4343064e-10, 2.7523691e-10, -6.1290805e-12, -6.9780011e-13, -1.2389148e-13, 6.7999676e-16, 1.2882728e-16, -1.8964054e-17, 1.1764786e-18, 1.609497e-19, 1.5306119e-20, -2.2293124e-21, 1.9846868e-22, -1.6260417e-23),
}  # fmt: skip


def rows(d8, d10, d17, d26, d31):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (218.03751, 2.8, 1.85883),  # 1
        (82.35139, 0.1, None),
        (82.35139, 11.899, 1.43875),
        (-810.40139, 0.12, None),
        (85.05284, 9.408, 1.43875),  # 5
        (4067.8119, 0.12, None),
        (68.60475, 6.318, 1.79755),
        (164.66272, d8, None),
        (156.84084, 1.0, 1.90001),
        (15.96329, d10, None),  # 10
        (54.7969, 1.0, 1.90001),
        (22.09459, 2.802, None),
        (-93.31855, 5.86, 1.94595),
        (-12.99403, 1.738, 1.90001),
        (55.95227, 0.3, None),  # 15
        (31.30356, 3.423, 1.80809),
        (15219.36934, d17, None),
        (0.0, 3.192, None),
        (28.49299, 2.854, 1.516),
        (53.61554, 10.014, None),  # 20
        (600.06212, 2.515, 1.85),
        (-72.25099, 1.502, None),
        (-317.07708, 4.924, 1.497),
        (-25.27877, 0.12, None),
        (-25.10443, 1.119, 1.89672),  # 25
        (-125.31384, d26, None),
        (-113.32813, 4.62, 1.497),
        (-19.28239, 1.272, 1.90001),
        (-91.98459, 0.831, None),
        (51.70764, 7.14, 1.58313),  # 30
        (-23.54073, d31, None),
        (-24.34499, 6.01, 1.61397),
        (-15.29387, 2.0, 1.918),
        (-21.33217, 2.0, None),
        (0.0, 33.0, 1.60859),  # 35
        (0.0, 13.2, 1.51633),
        (0.0, 8.348, None),  # 37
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
