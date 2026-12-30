"""Zoom lens, 10 elements, 100 to 172.3 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d18
    1: (62.505, 30.717, 137.911546),
    2: (30.971, 16.61, 168.054758),
    3: (9.146, 8.722, 204.002272),
}


def rows(d8, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (391.799, 10.11, 1.72),  # 1
        (2847.097, 0.35, None),
        (293.242, 4.8, 1.7432),
        (62.658, 27.42, None),
        (-921.594, 4.45, 1.7859),  # 5
        (98.022, 5.7, None),
        (93.31, 17.34, 1.80518),
        (672.809, d8, None),
        (236.97, 13.8, 1.6968),
        (-79.174, 4.83, 1.80518),  # 10
        (-228.707, d11, None),
        (70.678, 30.23, 1.757),
        (0.0, 4.31, None),
        (-142.441, 3.54, 1.6223),
        (65.421, 3.65, None),  # 15
        (214.797, 4.1, 1.834),
        (58.808, 14.87, 1.51633),
        (-71.314, d18, None),  # 18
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
