"""Zoom lens, 17 elements, 100 to 383 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d19
    1: (12.028, 58.005, 29.022),
    2: (59.129, 34.969, 4.957),
    3: (77.356, 0.826, 20.873),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (139.09, 7.07, 1.51633),  # 1
        (-903.63, 0.19, None),
        (75.05, 1.96, 1.80518),
        (52.73, 0.25, None),
        (52.65, 11.78, 1.48749),  # 5
        (973.29, 1.58, None),
        (470.33, 2.16, 1.51633),
        (74.28, 3.24, 1.5927),
        (109.87, d9, None),
        (-389.55, 1.57, 1.6968),  # 10
        (53.95, 3.46, None),
        (-60.06, 1.47, 1.6968),
        (54.48, 3.43, 1.80518),
        (-796.3, d14, None),
        (155.04, 3.73, 1.51633),  # 15
        (-77.37, 0.19, None),
        (-697.13, 4.42, 1.51633),
        (-50.21, 1.67, 1.8061),
        (-183.55, d19, None),
        (39.58, 3.51, 1.61375),  # 20
        (77.3, 1.27, None),
        (49.8, 1.92, 1.80518),
        (26.47, 3.89, 1.62606),
        (67.58, 43.47, None),
        (82.22, 2.92, 1.51633),  # 25
        (-149.39, 2.13, None),
        (-36.02, 1.42, 1.7725),
        (67.04, 4.37, 1.6727),
        (-91.14, 69.49, None),  # 29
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
