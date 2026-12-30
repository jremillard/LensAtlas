"""Zoom lens for a copying machine, 8 elements, magnification 0.5 to 2, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (518.756, 10.934, 9.066, 6.208, 13.792, 232.912),
    2: (471.017, 4.557, 15.443, 13.539, 6.461, 280.6501),
    3: (375.834, 0.5, 19.5, 19.5, 0.5, 375.8333),
    4: (280.608, 6.461, 13.539, 15.443, 4.557, 471.1199),
    5: (232.912, 13.792, 6.208, 9.066, 10.934, 518.7562),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-285.098, 3.5, 1.56732),  # 1
        (703.432, d2, None),
        (57.407, 13.959, 1.77249),
        (-1670.787, 4.571, None),
        (-395.437, 2.465, 1.65332),  # 5
        (44.192, 2.537, None),
        (83.592, 4.047, 1.66672),
        (548.047, d8, None),
        (0.0, d9, None),
        (-548.047, 4.047, 1.66672),  # 10
        (-83.592, 2.537, None),
        (-44.192, 2.465, 1.65332),
        (395.437, 4.571, None),
        (1670.787, 13.959, 1.77249),
        (-57.407, d15, None),  # 15
        (-703.432, 3.5, 1.56732),
        (285.098, d17, None),  # 17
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
