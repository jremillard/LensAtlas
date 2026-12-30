"""Zoom lens for a copying machine, 208 to 220 mm, 1.5x to 0.64x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (319.3, 4.8, 4.3, 4.3, 4.8, 494.12),
    2: (407.0, 0.7, 8.4, 8.4, 0.7, 406.42),
    3: (503.0, 5.8, 3.3, 3.3, 5.8, 310.42),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-123.28, 3.31, 1.516),  # 1
        (-361.83, d2, None),
        (64.43, 12.73, 1.717),
        (-180.59, 2.65, None),
        (-157.42, 2.97, 1.626),  # 5
        (50.62, 3.43, None),
        (118.27, 4.86, 1.723),
        (1383.3, d8, None),
        (0.0, d9, None),
        (-1383.3, 4.86, 1.723),  # 10
        (-118.27, 3.43, None),
        (-50.62, 2.97, 1.626),
        (157.42, 2.65, None),
        (180.59, 12.73, 1.717),
        (-64.43, d15, None),  # 15
        (361.83, 3.31, 1.516),
        (123.28, d17, None),  # 17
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
print(json.dumps(out))
