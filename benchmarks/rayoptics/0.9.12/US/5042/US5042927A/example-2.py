"""Zoom lens, 11 elements, 82.8 to 193.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d13, d18
    1: (1.86, 28.14, 0.45, 15.51, 39.98961),
    2: (25.29, 14.12, 13.11, 8.62, 43.74491),
    3: (39.16, 4.31, 18.3, 0.85, 53.30208),
}


def rows(d4, d7, d10, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (47.0, 1.8, 1.80518),  # 1
        (35.83, 0.33, None),
        (38.06, 5.0, 1.60311),
        (635.05, d4, None),
        (-48.21, 1.0, 1.834),  # 5
        (26.07, 2.8, 1.84666),
        (454.86, d7, None),
        (111.79, 1.0, 1.84666),
        (32.21, 4.9, 1.60311),
        (-36.41, d10, None),  # 10
        (27.44, 4.6, 1.51118),
        (-52.08, 1.0, 1.70154),
        (476.11, d13, None),
        (-174.26, 1.0, 1.7725),
        (27.3, 3.9, 1.69895),  # 15
        (-28.43, 1.33, None),
        (-27.74, 1.1, 1.83481),
        (38.84, d18, None),  # 18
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
