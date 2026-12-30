"""Zoom lens, 13 elements, 1 to 5.7 mm, f/1.85 to 1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.19, 2.4, 0.25, 0.816959),
    2: (1.74, 0.55, 0.56, 0.812644),
    3: (2.34, 0.36, 0.14, 0.818819),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (8.316, 0.173, 1.80518),  # 1
        (3.747, 0.847, 1.51633),
        (-8.737, 0.027, None),
        (2.965, 0.472, 1.58913),
        (9.946, d5, None),  # 5
        (38.512, 0.125, 1.7725),
        (1.388, 0.327, None),
        (-1.845, 0.111, 1.6968),
        (1.846, 0.319, 1.84666),
        (0.0, d10, None),  # 10
        (-2.723, 0.111, 1.71299),
        (-21.652, d12, None),
        (6.36, 0.277, 1.70154),
        (-3.347, 0.208, None),
        (0.0, 0.347, None),  # 15
        (4.488, 0.333, 1.744),
        (-4.488, 0.116, None),
        (-1.773, 0.111, 1.80518),
        (251.515, 0.069, None),
        (4.438, 0.333, 1.7725),  # 20
        (-3.399, 0.887, None),
        (2.675, 0.111, 1.80518),
        (1.339, 0.065, None),
        (2.158, 0.333, 1.65844),
        (-3.632, 0.555, None),  # 25
        (0.0, 0.833, 1.51633),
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
