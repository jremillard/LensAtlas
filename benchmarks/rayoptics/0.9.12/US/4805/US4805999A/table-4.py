"""Zoom lens for a copying machine, 8 elements, magnification 0.64 to 1.414, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (486.277, 8.413, 5.587, 3.683, 10.317, 295.8273),
    2: (465.779, 5.92, 8.08, 6.587, 7.413, 316.3701),
    3: (391.052, 2.5, 11.5, 11.5, 2.5, 391.052),
    4: (316.414, 7.413, 6.587, 8.08, 5.92, 465.6911),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (368.937, 3.5, 1.57501),  # 1
        (165.681, d2, None),
        (48.629, 10.0, 1.744),
        (179.999, 2.5, None),
        (187.562, 3.0, 1.62588),  # 5
        (37.475, 2.5, None),
        (62.204, 4.8, 1.67003),
        (123.945, d8, None),
        (0.0, d9, None),
        (-123.945, 4.8, 1.67003),  # 10
        (-62.204, 2.5, None),
        (-37.475, 3.0, 1.62588),
        (-187.562, 2.5, None),
        (-179.999, 10.0, 1.744),
        (-48.629, d15, None),  # 15
        (-165.681, 3.5, 1.57501),
        (-368.937, d17, None),  # 17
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
print(json.dumps(out))
