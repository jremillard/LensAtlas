"""Macro lens with image stabilizer, 9 elements, 80 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d15, d19
    1: (1e10, 4.0, 17.028, 34.7939),
    2: (211.18, 15.413, 12.15, 52.9128),
    3: (131.806, 25.531, 1.25, 75.7572),
}


def rows(d8, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (1613.632, 2.56, 1.51823),  # 1
        (-110.436, 0.12, None),
        (37.306, 4.0, 1.691),
        (251.068, 0.12, None),
        (19.099, 4.4, 1.691),  # 5
        (82.55, 0.248, None),
        (90.814, 2.0, 1.74),
        (14.803, d8, None),
        (-253.693, 2.0, 1.6968),
        (35.206, 1.5, None),  # 10
        (22.956, 2.0, 1.71736),
        (24.469, 3.2, None),
        (0.0, 3.76, None),
        (-28.577, 2.704, 1.834),
        (-26.963, d15, None),  # 15
        (-17.856, 2.24, 1.80741),
        (-22.026, 0.12, None),
        (142.052, 3.2, 1.58913),
        (-42.091, d19, None),  # 19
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
