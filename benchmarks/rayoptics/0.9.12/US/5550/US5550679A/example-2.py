"""Zoom projection lens, 9 elements, 104.27 to 166.84 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17, d19
    1: (49.9, 0.0, 198.0, 14.94417),
    2: (27.31, 35.01, 198.0, 14.92737),
    3: (7.55, 86.02, 198.0, 13.19869),
}


def rows(d6, d16, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (154.87, 3.6, 1.51633),  # 1
        (55.33, 10.2, None),
        (-1307.57, 3.2, 1.51633),
        (65.22, 18.68, None),
        (75.12, 6.22, 1.74077),  # 5
        (121.27, d6, None),
        (136.24, 7.7, 1.66672),
        (-169.24, 30.1, None),
        (-61.44, 2.8, 1.72825),
        (-194.22, 14.19, None),  # 10
        (-139.81, 3.1, 1.64769),
        (286.17, 2.03, None),
        (-983.59, 9.47, 1.51633),
        (-62.8, 0.2, None),
        (302.61, 8.71, 1.51633),  # 15
        (-108.03, d16, None),
        (0.0, d17, None),
        (140.0, 12.0, 1.51633),
        (0.0, d19, None),  # 19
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
