"""Zoom lens, 17 elements, 29 to 77.6 mm, f/2.86 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d12, d20, d32
    1: (1e10, 0.93938, 21.31286, 12.73417, 37.63201),
    2: (1e10, 24.79977, 7.73498, 3.99403, 61.79593),
    3: (1e10, 48.17001, 1.34092, 4.49317, 82.0066),
    4: (818.1055, 0.93938, 22.25178, 11.79525, 37.63201),
    5: (1412.0083, 24.79977, 8.37011, 3.3589, 61.79593),
    6: (2188.4106, 48.17001, 1.90731, 3.92678, 82.0066),
    7: (308.3856, 0.93938, 23.60618, 10.44085, 37.63201),
    8: (282.6795, 24.79977, 10.31641, 1.4126, 61.79593),
    9: (244.9934, 48.17001, 4.76931, 1.06478, 82.0066),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (9.2317, 2.1321e-06, -4.9393e-09, 8.0114e-13, -4.5786e-15),
    11: (-1.8597, -3.4743e-06, 1.1086e-08, -7.0306e-14, 4.9612e-14),
}  # fmt: skip


def rows(d5, d12, d20, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (922.406, 2.0, 1.834),  # 1
        (173.2713, 8.0, 1.49782),
        (-208.3079, 0.1, None),
        (63.0348, 5.5, 1.49782),
        (107.1998, d5, None),  # 5
        (87.0165, 1.7, 1.840421),
        (19.3175, 11.2137, None),
        (65.5226, 9.0, 1.7552),
        (-22.1122, 1.7, 1.772789),
        (270.4192, 4.0, None),  # 10
        (-31.1321, 1.7, 1.79631),
        (-73.0999, d12, None),
        (0.0, 3.0, None),
        (-104.647, 4.0, 1.5168),
        (-52.6211, 0.1, None),  # 15
        (-318.9001, 5.5, 1.5168),
        (-64.7452, 0.1, None),
        (60.2972, 12.0, 1.49782),
        (-39.9901, 2.0, 1.804581),
        (-102.3921, d20, None),  # 20
        (49.7528, 7.5, 1.61272),
        (-329.0999, 1.8, 1.713),
        (64.776, 7.0, None),
        (0.0, 5.0267, None),
        (83.3893, 2.0, 1.796681),  # 25
        (50.4081, 3.0, None),
        (137.6281, 7.0, 1.61272),
        (-62.4447, 0.1, None),
        (90.1249, 10.0, 1.6968),
        (-85.5857, 1.9555, None),  # 30
        (-48.6436, 2.0, 1.79631),
        (552.4782, d32, None),  # 32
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
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_5"] = magnification(lens)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_6"] = magnification(lens)
out["bf_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_7"] = magnification(lens)
out["bf_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_8"] = magnification(lens)
out["bf_8"] = focus(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_9"] = magnification(lens)
out["bf_9"] = focus(lens)
print(json.dumps(out))
