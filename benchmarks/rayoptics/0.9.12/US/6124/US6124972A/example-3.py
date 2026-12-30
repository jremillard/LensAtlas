"""Zoom lens, 14 elements, 75.99 to 291.99 mm, f/4.05 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d22, d26
    1: (4.0, 38.88, 4.0, 20.43, 19.05, 40.352525),
    2: (29.99, 24.09, 12.96, 13.0, 15.18, 57.472665),
    3: (59.0, 2.48, 28.08, 13.16, 2.99, 76.023648),
}


def rows(d5, d10, d16, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (94.35, 2.8, 1.80518),  # 1
        (61.27, 7.3, 1.51633),
        (-757.11, 0.2, None),
        (313.6, 3.6, 1.48749),
        (-481.24, d5, None),  # 5
        (-114.27, 1.5, 1.7725),
        (146.02, 2.5, None),
        (-71.58, 1.5, 1.60311),
        (41.03, 3.3, 1.84666),
        (109.42, d10, None),  # 10
        (127.6, 3.6, 1.48749),
        (-84.87, 0.2, None),
        (42.12, 5.3, 1.51633),
        (-76.46, 1.5, 1.834),
        (1363.46, 2.0, None),  # 15
        (0.0, d16, None),
        (-65.36, 2.5, 1.51633),
        (-78.94, d18, None),
        (76.31, 4.1, 1.6968),
        (-43.97, 1.7, None),  # 20
        (-38.11, 1.5, 1.84666),
        (-111.62, d22, None),
        (-58.91, 1.5, 1.7725),
        (35.27, 3.0, None),
        (44.47, 3.7, 1.74077),  # 25
        (-473.11, d26, None),  # 26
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
