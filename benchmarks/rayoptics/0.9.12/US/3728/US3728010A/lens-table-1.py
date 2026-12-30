"""Reproduction lens, 10 elements, 248.3 to 249.1 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d16, d18
    1: (553.8, 4.8, 4.8, 374.2),
    2: (512.6, 14.0, 14.0, 397.0),
    3: (476.5, 19.7, 19.7, 421.7),
    4: (447.4, 21.4, 21.4, 447.4),
    5: (423.9, 19.9, 19.9, 474.0),
    6: (404.8, 16.5, 16.5, 502.8),
    7: (389.4, 11.8, 11.8, 524.6),
    8: (377.4, 6.3, 6.3, 547.6),
}


def rows(d2, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (78.65, 6.58, 1.53996),  # 1
        (101.29, d2, None),
        (96.68, 3.29, 1.53172),
        (64.89, 1.48, None),
        (56.4, 12.77, 1.6779),  # 5
        (-150.04, 2.38, 1.62374),
        (44.58, 4.19, None),
        (59.5, 10.43, 1.589),
        (95.76, 8.43, None),
        (-95.76, 10.43, 1.589),  # 10
        (-59.5, 4.19, None),
        (-44.58, 2.38, 1.62374),
        (150.04, 12.77, 1.6779),
        (-56.4, 1.48, None),
        (-64.89, 3.29, 1.53172),  # 15
        (-96.68, d16, None),
        (-101.29, 6.58, 1.53996),
        (-78.65, d18, None),  # 18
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
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_4"] = abs(magnification(lens))
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_5"] = abs(magnification(lens))
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_6"] = abs(magnification(lens))
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table)
out["f_7"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_7"] = abs(magnification(lens))
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table)
out["f_8"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_8"] = abs(magnification(lens))
print(json.dumps(out))
