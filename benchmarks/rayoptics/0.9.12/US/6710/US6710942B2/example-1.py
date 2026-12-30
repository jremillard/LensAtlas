"""Super wide-angle lens, 20.6 mm, f/1.44, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d21, d23
    1: (1e10, 4.78062, 0.78582, 37.99456),
    2: (813.8674, 3.93155, 1.08299, 38.54646),
    3: (812.6091, 4.04436, 0.96989, 38.54676),
    4: (811.9113, 4.10699, 0.90707, 38.54694),
    5: (177.189, 1.46722, 1.61417, 40.47961),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-0.5445, -1.2897e-06, -3.55915e-06, 0.0, 1.16553e-08, 0.0, -4.93137e-11, 0.0, 7.22449e-14, 0.0, -2.289e-17, 0.0, -5.8611e-20),
    8: (-0.2939, 1.6426e-05, -2.85728e-06, 8.6437e-08, 3.28704e-09, 7.7911e-11, -5.94481e-11, 0.0, 8.51567e-14, 0.0, -2.1538e-17, 0.0, 0.0),
    19: (3.592, 0.0, 2.25914e-05, 0.0, 2.95104e-08, 0.0, -3.04872e-11, 0.0, 1.92279e-14, 0.0, -5.8286e-17, 0.0, 2.1866e-19),
}  # fmt: skip


def rows(d5, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (75.1005, 2.0, 1.804),  # 1
        (23.5, 0.2, 1.55307),
        (18.5837, 14.8, None),
        (61.9662, 5.0, 1.84666),
        (519.6648, d5, None),  # 5
        (86.2206, 1.7, 1.7725),
        (26.07, 0.05, 1.55307),
        (24.7639, 6.55, None),
        (39.0253, 8.0, 1.48749),
        (-42.1202, 1.5, 1.6516),  # 10
        (271.4842, 0.1, None),
        (33.8661, 7.15, 1.8061),
        (-106.4412, 0.1, None),
        (58.4075, 2.0, 1.48749),
        (38.8724, 5.5, None),  # 15
        (0.0, 7.0, None),
        (-22.1157, 1.5, 1.84666),
        (42.2974, 5.5, 1.740144),
        (-49.5614, 0.1, None),
        (2239.142, 5.0, 1.7725),  # 20
        (-43.8031, d21, None),
        (-95.5595, 5.5, 1.7725),
        (-28.3706, d23, None),  # 23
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_5"] = magnification(lens)
out["image_5"] = focus(lens)
print(json.dumps(out))
