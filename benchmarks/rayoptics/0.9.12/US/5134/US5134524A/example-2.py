"""Zoom lens, 12 elements, 1 to 5.63 mm, f/1.85 to 2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d25
    1: (0.24, 1.27, 0.26, 0.74, 0.88592),
    2: (2.25, 0.15, 0.59, 0.51, 1.128009),
    3: (3.44, 0.14, 0.15, 0.86, 0.76533),
}


def rows(d5, d10, d11, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (10.3421, 0.1413, 1.80518),  # 1
        (3.9992, 0.5109, 1.51633),
        (-15.7603, 0.0217, None),
        (3.6596, 0.3696, 1.65844),
        (18.5189, d5, None),  # 5
        (8.9176, 0.087, 1.834),
        (0.8316, 0.2174, None),
        (-0.9693, 0.087, 1.51742),
        (1.3094, 0.25, 1.84666),
        (-4.3621, d10, None),  # 10
        (0.0, d11, None),
        (3.8602, 0.3152, 1.6968),
        (-2.0725, 0.087, None),
        (-1.3745, 0.087, 1.80518),
        (-2.7142, 0.0163, None),  # 15
        (1.4873, 0.2065, 1.51633),
        (2.6167, d17, None),
        (3.5822, 0.087, 1.84666),
        (1.6018, 0.1304, None),
        (7.4759, 0.2717, 1.62299),  # 20
        (-2.1362, 0.0163, None),
        (1.8207, 0.2609, 1.51633),
        (0.0, 0.5435, None),
        (0.0, 0.6522, 1.51633),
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
