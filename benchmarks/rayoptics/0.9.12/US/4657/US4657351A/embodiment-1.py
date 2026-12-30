"""Zoom lens, 15 elements, 28.6 to 131 mm, f/4 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d17, d28
    1: (0.5, 21.68, 14.77, 37.140545),
    2: (5.82, 18.11, 13.01, 41.581626),
    3: (14.43, 12.77, 9.75, 49.714906),
    4: (29.95, 4.03, 2.96, 65.234075),
    5: (34.12, 1.55, 1.28, 68.168038),
}


def rows(d6, d13, d17, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (324.78, 1.5, 1.86074),  # 1
        (88.38, 2.0, None),
        (151.51, 8.0, 1.713),
        (-134.26, 0.1, None),
        (41.29, 4.8, 1.62041),  # 5
        (94.53, d6, None),
        (65.11, 1.0, 1.80411),
        (20.78, 6.0, None),
        (-34.06, 1.0, 1.80411),
        (50.02, 1.0, None),  # 10
        (42.35, 5.0, 1.80518),
        (-25.19, 1.0, 1.79668),
        (126.74, d13, None),
        (33.3, 5.0, 1.62041),
        (-31.52, 1.0, None),  # 15
        (-24.58, 1.2, 1.80518),
        (-52.53, d17, None),
        (60.35, 3.8, 1.62041),
        (-152.22, 0.1, None),
        (32.11, 3.5, 1.62041),  # 20
        (108.18, 3.5, None),
        (-100.29, 1.0, 1.7443),
        (26.85, 4.2, None),
        (-152.35, 3.4, 1.62041),
        (-34.45, 0.1, None),  # 25
        (60.65, 8.0, 1.60311),
        (-21.58, 1.0, 1.79631),
        (-209.93, d28, None),  # 28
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
