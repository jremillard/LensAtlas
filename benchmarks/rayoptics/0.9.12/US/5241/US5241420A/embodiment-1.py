"""Zoom lens, 17 elements, 36.13 to 131.5 mm, f/4.6 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d29, d33
    1: (1.2, 17.5, 7.5, 5.45, 38.443116),
    2: (13.445, 8.899, 3.744, 18.921, 38.443642),
    3: (24.445, 1.2, 1.285, 30.6, 38.445849),
}


def rows(d5, d14, d21, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (95.7459, 1.94, 1.80518),  # 1
        (50.5189, 5.6, 1.60311),
        (-274.783, 0.15, None),
        (31.114, 4.3, 1.497),
        (56.1103, d5, None),  # 5
        (78.2872, 1.1, 1.834),
        (15.5792, 4.0968, None),
        (-96.8212, 0.9, 1.8061),
        (42.1872, 0.15, None),
        (26.0033, 3.75, 1.84666),  # 10
        (-26.7562, 0.8, 1.7725),
        (-223.3242, 0.918, None),
        (-27.1344, 0.85, 1.834),
        (-135.1278, d14, None),
        (0.0, 1.15, None),  # 15
        (49.3507, 2.38, 1.6779),
        (-58.3785, 0.15, None),
        (27.0622, 2.48, 1.48749),
        (-224.2899, 0.5237, None),
        (-42.6516, 1.21, 1.80518),  # 20
        (229.231, d21, None),
        (68.7773, 2.46, 1.74),
        (-80.3757, 0.55, None),
        (46.9485, 2.0, 1.80518),
        (18.6656, 2.1, None),  # 25
        (82.2991, 2.32, 1.48749),
        (-54.9843, 0.15, None),
        (17.5907, 2.64, 1.57501),
        (18.9925, d29, None),
        (249.1056, 3.75, 1.61293),  # 30
        (-32.6587, 1.15, None),
        (-29.6744, 1.43, 1.834),
        (-223.2953, d33, None),  # 33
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
