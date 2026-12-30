"""Zoom lens, 14 elements, 1 to 5.87 mm, f/1.4 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d25
    1: (0.054, 1.753, 0.027, 1.033487),
    2: (1.948, 0.608, 1.066, 1.135049),
    3: (2.809, 0.088, 1.859, 0.8583939),
}


def rows(d5, d10, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (12.491, 0.18, 1.80518),  # 1
        (4.13, 0.97, 1.51633),
        (-21.455, 0.01, None),
        (3.771, 0.62, 1.6968),
        (20.465, d5, None),  # 5
        (3.542, 0.1, 1.7725),
        (1.357, 0.39, None),
        (-1.566, 0.1, 1.7725),
        (1.72, 0.31, 1.84666),
        (-26.845, d10, None),  # 10
        (11.271, 0.22, 1.7725),
        (-5.926, 0.01, None),
        (9.056, 0.34, 1.7495),
        (-1.237, 0.09, 1.84666),
        (-2.946, d15, None),  # 15
        (0.0, 0.09, None),
        (1.238, 0.35, 1.6516),
        (-1.835, 0.11, 1.8061),
        (2.262, 0.01, None),
        (0.903, 0.18, 1.6968),  # 20
        (1.39, 0.09, None),
        (4.567, 0.09, 1.80518),
        (0.763, 0.18, None),
        (12.128, 0.26, 1.72342),
        (-1.264, d25, None),  # 25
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
