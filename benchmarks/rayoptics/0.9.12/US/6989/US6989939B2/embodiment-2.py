"""Zoom projector lens 15.3 to 18.3 mm F/2, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.76  # no value depends on it

POSITIONS = {  # d10, d19, d22, d26, d30
    1: (11.9, 1.47, 1.0, 3.0, 4.4),
    2: (7.75, 1.96, 5.53, 2.33, 4.21),
    3: (0.48, 3.28, 13.88, 0.15, 3.99),
}


def rows(d10, d19, d22, d26, d30):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (123.812, 3.811, 1.51633),  # 1
        (-311.006, 0.15, None),
        (52.482, 1.7, 1.6968),
        (24.197, 4.815, None),
        (116.908, 1.7, 1.6968),  # 5
        (32.549, 7.522, None),
        (-29.619, 1.7, 1.6968),
        (117.55, 6.366, None),
        (-123.304, 4.773, 1.834),
        (-35.252, d10, None),  # 10
        (80.895, 4.891, 1.6398),
        (-90.556, 26.694, None),
        (374.281, 1.7, 1.72),
        (19.853, 1.14497, None),
        (28.366, 2.91551, 1.61293),  # 15
        (96.68, 11.971, None),
        (0.0, 0.3, None),
        (50.441, 4.457, 1.65844),
        (-31.225, d19, None),
        (-43.587, 1.7, 1.834),  # 20
        (31.14, 4.955, 1.51633),
        (-31.15, d22, None),
        (-26.247, 2.2, 1.834),
        (58.237, 0.15, None),
        (49.007, 5.542, 1.80518),  # 25
        (-29.326, d26, None),
        (-38.974, 1.7, 1.80518),
        (26.858, 11.775, 1.60311),
        (-19.557, 2.1, 1.84666),
        (-30.998, d30, None),  # 30
        (72.772, 5.087, 1.84666),
        (-88.527, 1.0, None),
        (0.0, 60.0, 1.744),
        (0.0, 6.0, 1.51633),
        (0.0, 8.944265, None),  # 35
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
