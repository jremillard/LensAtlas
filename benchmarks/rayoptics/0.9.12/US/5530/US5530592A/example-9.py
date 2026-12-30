"""Zoom lens, 14 elements, 1 to 12.65 mm, f/1.6 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d20, d30
    1: (0.31, 6.38, 1.84, 0.9714621),
    2: (3.95, 1.96, 1.77, 1.841634),
    3: (6.37, 0.33, 1.84, 0.9673651),
}


def rows(d6, d12, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (35.931, 0.391, 1.80518),  # 1
        (8.393, 0.342, None),
        (12.05, 1.239, 1.6968),
        (-36.035, 0.043, None),
        (6.37, 1.043, 1.6968),  # 5
        (58.643, d6, None),
        (9.634, 0.173, 1.883),
        (1.857, 0.844, None),
        (-3.185, 0.152, 1.6968),
        (3.14, 0.217, None),  # 10
        (3.696, 0.5, 1.84666),
        (-21.979, d12, None),
        (0.0, 0.326, None),
        (-31.104, 0.152, 1.60311),
        (4.653, 0.264, None),  # 15
        (-9.342, 0.434, 1.60342),
        (-4.592, 0.652, None),
        (4.592, 0.239, 1.60342),
        (-2.721, 0.195, 1.7859),
        (-51.472, d20, None),  # 20
        (47.709, 0.652, 1.51633),
        (-4.925, 0.032, None),
        (11.157, 0.195, 1.80518),
        (2.984, 1.13, 1.48749),
        (-23.396, 0.032, None),  # 25
        (5.008, 0.739, 1.48749),
        (-15.87, 0.869, None),
        (0.0, 0.543, 1.51633),
        (0.0, 4.347, 1.60342),
        (0.0, d30, None),  # 30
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
