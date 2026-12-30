"""Zoom lens, 12 elements, 33.48 to 93.31 mm, f/4.21 to 7.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d22
    1: (77.12, 7.44, 47.108492),
    2: (55.11, 16.24, 45.632457),
    3: (39.43, 25.86, 43.644581),
    4: (21.66, 43.86, 38.81186),
    5: (2.0, 88.13, 21.083551),
}


def rows(d10, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (1428.76, 6.76, 1.48749),  # 1
        (-275.19, 4.8, None),
        (207.32, 6.0, 1.48749),
        (46.57, 8.0, None),
        (198.31, 5.0, 1.48749),  # 5
        (44.51, 6.69, None),
        (258.05, 5.0, 1.48749),
        (42.22, 13.0, None),
        (53.29, 5.6, 1.71736),
        (106.27, d10, None),  # 10
        (79.51, 4.7, 1.804),
        (38.89, 9.07, 1.48749),
        (-174.55, 0.2, None),
        (45.91, 16.09, 1.62014),
        (-54.09, 27.0, 1.6134),  # 15
        (18.81, 4.62, 1.48749),
        (76.76, 2.27, None),
        (139.08, 3.21, 1.54739),
        (-79.51, 1.0, None),
        (0.0, d20, None),  # 20
        (-50.43, 6.37, 1.72825),
        (-50.43, d22, None),  # 22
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
