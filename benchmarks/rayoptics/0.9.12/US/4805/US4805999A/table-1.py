"""Zoom lens for a copying machine, 8 elements, magnification 0.5 to 2, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (519.322, 10.945, 9.055, 6.195, 13.805, 233.2733),
    2: (451.028, 2.794, 17.206, 15.711, 4.284, 301.5856),
    3: (376.297, 0.5, 19.5, 19.5, 0.5, 376.2964),
    4: (301.617, 4.289, 15.711, 17.206, 2.794, 450.9312),
    5: (233.273, 13.805, 6.195, 9.055, 10.945, 519.3231),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-214.792, 3.516, 1.57501),  # 1
        (4704.773, d2, None),
        (57.788, 13.431, 1.744),
        (-430.213, 4.033, None),
        (-230.859, 2.979, 1.62004),  # 5
        (44.928, 2.448, None),
        (94.978, 5.168, 1.66892),
        (802.529, d8, None),
        (0.0, d9, None),
        (-802.529, 5.168, 1.66892),  # 10
        (-94.978, 2.448, None),
        (-44.928, 2.979, 1.62004),
        (230.859, 4.033, None),
        (430.213, 13.431, 1.744),
        (-57.788, d15, None),  # 15
        (-4704.773, 3.516, 1.57501),
        (214.792, d17, None),  # 17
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
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
print(json.dumps(out))
