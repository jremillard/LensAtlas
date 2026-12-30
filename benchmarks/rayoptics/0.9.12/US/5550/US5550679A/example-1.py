"""Zoom projection lens, 9 elements, 104.93 to 167.77 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17, d19
    1: (47.89, 0.0, 201.5, 14.66956),
    2: (25.99, 36.31, 201.5, 14.75913),
    3: (7.01, 86.45, 201.5, 15.08713),
}


def rows(d6, d16, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (202.99, 3.6, 1.51633),  # 1
        (57.14, 11.45, None),
        (734.76, 3.2, 1.62299),
        (69.13, 17.22, None),
        (76.39, 6.9, 1.80518),  # 5
        (121.92, d6, None),
        (132.71, 8.2, 1.65844),
        (-197.75, 35.03, None),
        (-58.77, 2.8, 1.74077),
        (-217.33, 10.05, None),  # 10
        (-190.54, 3.1, 1.64769),
        (297.15, 1.84, None),
        (-1548.2, 9.65, 1.62299),
        (-70.36, 0.2, None),
        (553.57, 8.9, 1.51633),  # 15
        (-100.82, d16, None),
        (0.0, d17, None),
        (140.07, 13.5, 1.51633),
        (96193.09, d19, None),  # 19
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
