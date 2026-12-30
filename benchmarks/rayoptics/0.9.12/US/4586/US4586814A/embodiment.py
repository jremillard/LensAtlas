"""Zoom lens for copying machines, 0.64 to 1.21 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (422.8, 0.9, 8.63, 8.63, 0.9, 422.8),
    2: (379.63, 1.74, 7.87, 7.87, 1.74, 466.86),
    3: (477.61, 2.3, 7.31, 7.31, 2.3, 368.64),
    4: (486.29, 2.81, 6.8, 6.8, 2.81, 359.97),
    5: (513.58, 5.0, 4.61, 4.61, 5.0, 332.39),
    6: (523.92, 6.0, 3.62, 3.62, 6.0, 322.23),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-141.56, 3.3, 1.49171),  # 1
        (-594.13, d2, None),
        (56.82, 12.0, 1.70154),
        (-135.18, 1.06, None),
        (-124.69, 2.7, 1.6398),  # 5
        (46.33, 3.18, None),
        (108.79, 5.5, 1.72),
        (652.03, d8, None),
        (0.0, d9, None),
        (-652.03, 5.5, 1.72),  # 10
        (-108.79, 3.18, None),
        (-46.33, 2.7, 1.6398),
        (124.69, 1.06, None),
        (135.18, 12.0, 1.70154),
        (-56.82, d15, None),  # 15
        (594.13, 3.3, 1.49171),
        (141.56, d17, None),  # 17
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
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
