"""Zoom lens, 14 elements, 1 to 5.7 mm, f/2 to 2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.11, 1.83, 0.17, 0.9535764),
    2: (1.3, 0.39, 0.42, 0.9460344),
    3: (1.78, 0.25, 0.09, 0.941748),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (5.579, 0.105, 1.80518),  # 1
        (2.666, 0.414, 1.51633),
        (-5.535, 0.017, None),
        (2.095, 0.229, 1.58913),
        (4.923, d5, None),  # 5
        (7.214, 0.07, 1.6968),
        (1.065, 0.199, None),
        (-1.246, 0.07, 1.6968),
        (1.246, 0.194, 1.84666),
        (10.902, d10, None),  # 10
        (-2.16, 0.07, 1.6968),
        (-42.541, d12, None),
        (8.949, 0.256, 1.6968),
        (-1.821, 0.291, None),
        (0.0, 0.159, None),  # 15
        (2.592, 0.282, 1.58913),
        (-3.507, 0.078, None),
        (-1.703, 0.088, 1.80518),
        (-96.552, 0.013, None),
        (1.883, 0.264, 1.54814),  # 20
        (-7.206, 0.896, None),
        (1.458, 0.07, 1.834),
        (0.954, 0.07, None),
        (2.022, 0.22, 1.51823),
        (-2.496, 0.441, None),  # 25
        (0.0, 0.485, 1.51633),
        (0.0, d27, None),  # 27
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
