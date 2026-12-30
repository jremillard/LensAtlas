"""Zoom lens, 8 elements, 100 to 173.85 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (89.05, 104.358513),
    2: (29.79, 126.98292),
    3: (2.53, 145.078733),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (115.208, 5.13, 1.60311),  # 1
        (56.68, 22.72, None),
        (-292.025, 4.36, 1.66892),
        (284.295, 2.28, None),
        (94.875, 9.5, 1.6668),  # 5
        (270.102, d6, None),
        (127.162, 7.12, 1.6968),
        (-1416.24, 0.26, None),
        (62.791, 8.53, 1.6968),
        (193.695, 5.74, None),  # 10
        (74.598, 8.02, 1.60311),
        (108.236, 2.72, None),
        (1246.1, 8.05, 1.80518),
        (44.149, 15.87, None),
        (234.386, 8.64, 1.63636),  # 15
        (-128.867, d16, None),  # 16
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
