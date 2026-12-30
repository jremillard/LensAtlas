"""Zoom lens, 12 elements, 1 to 5.53 mm, f/1.25 to 1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d13, d25
    1: (0.19, 2.43, 0.339, 0.936, 0.205386),
    2: (1.254, 1.366, 1.04, 0.235, 0.205446),
    3: (2.231, 0.39, 0.126, 1.149, 0.206735),
}


def rows(d5, d10, d11, d13, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (6.956, 0.17, 1.80518),  # 1
        (3.245, 0.851, 1.60311),
        (-31.949, 0.016, None),
        (3.867, 0.446, 1.6968),
        (29.817, d5, None),  # 5
        (-48.47, 0.106, 1.7725),
        (1.593, 0.329, None),
        (-1.856, 0.106, 1.6968),
        (1.538, 0.276, 1.84666),
        (15.081, d10, None),  # 10
        (0.0, d11, None),
        (5.602, 0.478, 1.51633),
        (-3.808, d13, None),
        (2.912, 0.425, 1.7432),
        (-19.94, 0.177, None),  # 15
        (-3.039, 0.106, 1.84666),
        (15.491, 0.016, None),
        (2.443, 0.446, 1.6968),
        (-15.046, 0.687, None),
        (1.649, 0.117, 1.80518),  # 20
        (0.967, 0.463, None),
        (1.542, 0.531, 1.7725),
        (-9.172, 0.319, None),
        (0.0, 0.585, 1.51633),
        (0.0, d25, None),  # 25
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
