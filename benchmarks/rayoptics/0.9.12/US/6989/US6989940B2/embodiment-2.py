"""Zoom projection lens, 1.5 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d12, d15, d18
    1: (0.379, 0.012, 0.163, 0.36),
    2: (0.168, 0.044, 0.396, 0.306),
    3: (0.008, 0.088, 0.672, 0.145),
}


def rows(d8, d12, d15, d18):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (1.892, 0.109, 1.834),  # 1
        (0.0, 0.291, None),
        (-17.355, 0.041, 1.497),
        (0.724, 0.114, None),
        (-1.295, 0.038, 1.72047),  # 5
        (1.408, 0.1, None),
        (2.005, 0.061, 1.834),
        (-15.046, d8, None),
        (2.084, 0.107, 1.72916),
        (-2.084, 0.148, None),  # 10
        (0.892, 0.066, 1.804),
        (3.452, d12, None),
        (0.871, 0.123, 1.618),
        (-1.544, 0.032, 1.69895),
        (0.529, d15, None),  # 15
        (-1.593, 0.029, 1.56384),
        (0.737, 0.067, 1.801),
        (5.369, d18, None),
        (-0.848, 0.035, 1.68893),
        (2.068, 0.035, None),  # 20
        (-4.715, 0.077, 1.7725),
        (-0.932, 0.004, None),
        (1.43, 0.097, 1.804),
        (-3.025, 0.154, None),
        (1.226, 0.09, 1.60311),  # 25
        (0.0, 0.117, None),
        (0.0, 0.549, 1.51633),
        (0.0, 0.08167578, None),  # 28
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
