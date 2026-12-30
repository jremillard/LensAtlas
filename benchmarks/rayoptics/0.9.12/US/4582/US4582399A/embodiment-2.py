"""Zoom lens, 12 elements, 76 to 146 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d13, d22
    1: (1e10, 2.203, 22.119, 8.859, 52.84027),
    2: (3754.5, 5.27, 22.119, 8.859, 52.84027),
    3: (1e10, 28.93, 0.9, 3.352, 52.84009),
    4: (7505.0, 30.443, 0.9, 3.352, 52.84008),
}


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (114.6273, 6.5, 1.617),  # 1
        (-123.3064, 2.5, 1.80518),
        (-742.6218, 0.2, None),
        (113.217, 4.0, 1.48749),
        (-1444.3487, d5, None),  # 5
        (-144.9817, 4.0, 1.80518),
        (-43.5873, 1.7, 1.48749),
        (49.7389, 4.4, None),
        (-40.8422, 1.4, 1.617),
        (171.2489, d10, None),  # 10
        (124.8815, 6.5, 1.51112),
        (-24.4313, 2.0, 1.69895),
        (-49.0791, d13, None),
        (0.0, 1.5, None),
        (23.7091, 6.7, 1.48749),  # 15
        (-2632.2362, 0.7, None),
        (444.5448, 2.1369, 1.834),
        (71.7015, 20.1407, None),
        (70.0214, 3.2, 1.8044),
        (-543.4698, 3.7, None),  # 20
        (-20.3811, 2.0, 1.7725),
        (-39.1623, d22, None),  # 22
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
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
