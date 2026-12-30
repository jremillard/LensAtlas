"""Zoom lens, 13 elements, 36 to 97 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20, d24
    1: (0.6, 17.5, 10.0, 35.40626),
    2: (8.8, 8.869, 8.3, 45.74145),
    3: (16.809, 1.804, 7.1, 54.00293),
}


def rows(d5, d15, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (100.0, 1.7, 1.80518),  # 1
        (41.322, 7.5, 1.6968),
        (222.539, 0.1, None),
        (41.621, 4.7, 1.6968),
        (154.849, d5, None),  # 5
        (72.743, 1.3, 1.67),
        (15.934, 6.0, None),
        (-171.978, 2.0, 1.744),
        (-65.535, 0.5, None),
        (-74.147, 1.0, 1.67),  # 10
        (29.596, 0.1, None),
        (22.219, 3.3, 1.80518),
        (202.91, 1.742, None),
        (-34.299, 1.0, 1.67),
        (179.762, d15, None),  # 15
        (-812.018, 2.5, 1.62135),
        (-31.143, 0.15, None),
        (17.895, 6.0, 1.50137),
        (-23.486, 4.0, 1.80741),
        (63.062, d20, None),  # 20
        (334.84, 4.0, 1.671),
        (-23.429, 5.8, None),
        (-14.642, 1.5, 1.8075),
        (-23.898, d24, None),  # 24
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
