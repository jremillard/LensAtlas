"""Zoom lens for a copying machine, 8 elements, magnification 0.5 to 2, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (525.502, 12.232, 7.768, 4.897, 15.103, 238.4134),
    2: (456.767, 4.234, 15.766, 14.27, 5.73, 307.1437),
    3: (381.957, 2.0, 18.0, 18.0, 2.0, 381.9561),
    4: (307.188, 5.73, 14.27, 15.766, 4.234, 456.6783),
    5: (238.413, 15.103, 4.897, 7.768, 12.232, 525.5038),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-1632.519, 3.463, 1.58144),  # 1
        (238.107, d2, None),
        (44.4, 10.0, 1.744),
        (141.792, 2.5, None),
        (223.222, 3.03, 1.62588),  # 5
        (35.949, 3.169, None),
        (69.437, 4.762, 1.67003),
        (267.275, d8, None),
        (0.0, d9, None),
        (-267.275, 4.762, 1.67003),  # 10
        (-69.437, 3.169, None),
        (-35.949, 3.03, 1.62588),
        (-223.222, 2.5, None),
        (-141.792, 10.0, 1.744),
        (-44.4, d15, None),  # 15
        (-238.107, 3.463, 1.58144),
        (1632.519, d17, None),  # 17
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
