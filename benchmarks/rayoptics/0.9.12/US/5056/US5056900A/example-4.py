"""Zoom lens, 13 elements, 1 to 5.7 mm, f/1.65 to 1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.17, 2.48, 0.22, 0.863745),
    2: (1.74, 0.59, 0.55, 0.857654),
    3: (2.36, 0.36, 0.16, 0.851423),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (8.403, 0.173, 1.80518),  # 1
        (3.743, 0.791, 1.51633),
        (-9.802, 0.02, None),
        (3.027, 0.458, 1.60311),
        (11.662, d5, None),  # 5
        (22.998, 0.125, 1.7725),
        (1.354, 0.314, None),
        (-1.833, 0.111, 1.6968),
        (1.833, 0.305, 1.84666),
        (0.0, d10, None),  # 10
        (-2.348, 0.125, 1.71299),
        (-9.719, d12, None),
        (18.665, 0.347, 1.70154),
        (-2.496, 0.208, None),
        (0.0, 0.278, None),  # 15
        (4.604, 0.388, 1.744),
        (-4.604, 0.136, None),
        (-1.914, 0.138, 1.80518),
        (11.168, 0.138, None),
        (4.64, 0.402, 1.7725),  # 20
        (-3.423, 1.208, None),
        (2.715, 0.111, 1.80518),
        (1.502, 0.078, None),
        (2.58, 0.333, 1.71299),
        (-3.965, 0.555, None),  # 25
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
