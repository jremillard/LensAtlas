"""Zoom lens, 12 elements, 103 to 197 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (1.63, 16.56, 4.0, 43.15234),
    2: (25.14, 8.58, 1.52, 43.185074),
    3: (37.26, 0.72, 4.0, 43.195783),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (75.54, 2.2, 1.80518),  # 1
        (48.97, 7.0, 1.53996),
        (-384.66, 0.15, None),
        (157.01, 3.0, 1.51633),
        (315.56, d5, None),  # 5
        (-360.24, 1.6, 1.71285),
        (44.79, 4.13, None),
        (-42.08, 1.6, 1.7432),
        (39.05, 5.0, 1.80518),
        (-131.66, d10, None),  # 10
        (168.47, 6.8, 1.62374),
        (-30.21, 1.5, 1.80518),
        (-54.76, d13, None),
        (0.0, 1.5, None),
        (53.59, 8.0, 1.6393),  # 15
        (-81.31, 1.9, 1.84666),
        (904.24, 70.65, None),
        (-25.9, 1.78, 1.6935),
        (-38.22, 0.15, None),
        (61.74, 3.6, 1.6727),  # 20
        (82.98, d21, None),  # 21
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
