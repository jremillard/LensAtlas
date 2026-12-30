"""Zoom projection lens for three panels, 28.7-37.3 mm, F/1.7-2, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d14, d17, d22
    1: (13.05, 6.49, 1.28, 5.75, 0.5),
    2: (5.98, 6.51, 1.87, 6.08, 6.62),
    3: (0.65, 6.83, 2.56, 5.85, 11.17),
}


def rows(d8, d12, d14, d17, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (236.89, 3.63, 1.51633),  # 1
        (-121.47, 0.2, None),
        (120.213, 1.6, 1.60311),
        (29.385, 7.5, None),
        (-41.923, 1.35, 1.51823),  # 5
        (41.922, 6.08, None),
        (90.81, 3.0, 1.834),
        (-194.97, d8, None),
        (52.2, 4.3, 1.79952),
        (-67.5, 0.79, None),  # 10
        (-42.972, 1.1, 1.84666),
        (-84.703, d12, None),
        (40.775, 5.61, 1.6968),
        (-74.567, d14, None),
        (0.0, 4.3, None),  # 15
        (-78.041, 0.95, 1.51742),
        (22.227, d17, None),
        (-17.501, 1.2, 1.80518),
        (39.858, 5.88, 1.63854),
        (-23.92, 0.2, None),  # 20
        (-76.258, 2.87, 1.834),
        (-32.382, d22, None),
        (55.523, 4.3, 1.8061),
        (-276.575, 3.0, None),
        (0.0, 35.0, 1.62299),  # 25
        (0.0, 0.2, None),
        (91.626, 2.0, 1.834),
        (0.0, 5.856912, None),  # 28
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
