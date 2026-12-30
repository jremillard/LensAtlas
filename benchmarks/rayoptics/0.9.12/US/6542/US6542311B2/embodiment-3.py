"""Zoom projection lens, 1.15 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d14, d16
    1: (0.266, 0.282, 0.132, 0.353),
    2: (0.205, 0.249, 0.275, 0.302),
    3: (0.158, 0.218, 0.407, 0.249),
}


def rows(d6, d10, d14, d16):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (1.917, 0.182, 1.51633),  # 1
        (4.24, 0.008, None),
        (1.705, 0.05, 1.804),
        (0.722, 0.33, None),
        (-3.201, 0.05, 1.48749),  # 5
        (1.812, d6, None),
        (10.702, 0.138, 1.84666),
        (-3.168, 0.008, None),
        (1.197, 0.226, 1.713),
        (-6.481, d10, None),  # 10
        (-18.579, 0.038, 1.7552),
        (1.682, 0.003, None),
        (1.863, 0.144, 1.48749),
        (-1.403, d14, None),
        (1.893, 0.038, 1.713),  # 15
        (0.927, d16, None),
        (-0.474, 0.042, 1.80518),
        (2.715, 0.317, 1.57135),
        (-0.741, 0.008, None),
        (-19.751, 0.275, 1.804),  # 20
        (-1.196, 0.008, None),
        (2.357, 0.238, 1.7725),
        (-6.755, 0.4, None),
        (0.0, 1.144, 1.51633),
        (0.0, 0.06368278, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
