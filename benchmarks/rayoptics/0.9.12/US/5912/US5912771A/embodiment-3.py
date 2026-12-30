"""Zoom lens, 9 elements, 4.61 to 13.2 mm, f/2.2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d8, d9, d18, d20
    1: (1.4, 8.05, 5.05, 1.79, -0.006225),
    2: (6.05, 3.4, 3.42, 3.42, -0.009798),
    3: (8.25, 1.2, 0.79, 6.05, -0.008748),
}


def rows(d2, d8, d9, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (16.761, 2.9, 1.48749),  # 1
        (295.051, d2, None),
        (14.358, 1.0, 1.804),
        (4.188, 2.29, None),
        (-12.76, 0.9, 1.7725),  # 5
        (36.751, 0.1, None),
        (10.145, 1.56, 1.84666),
        (58.464, d8, None),
        (0.0, d9, None),
        (24.576, 1.67, 1.804),  # 10
        (-14.819, 0.1, None),
        (6.274, 2.81, 1.58913),
        (-10.537, 1.0, 1.84666),
        (13.556, 1.39, None),
        (8.821, 1.0, 1.80518),  # 15
        (4.205, 1.75, None),
        (8.187, 2.04, 1.71736),
        (-21.665, d18, None),
        (0.0, 3.14, 1.51633),
        (0.0, d20, None),  # 20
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
