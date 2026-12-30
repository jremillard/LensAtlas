"""Zoom lens, 13 elements, 36 to 82.5 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d15, d24
    1: (0.7, 18.0, 2.0, 37.60248),
    2: (8.145, 7.752, 4.803, 37.60306),
    3: (17.142, 1.0, 2.557, 37.60685),
}


def rows(d5, d13, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (100.0, 1.7, 1.80518),  # 1
        (41.667, 11.0, 1.6968),
        (342.079, 0.1, None),
        (39.404, 7.0, 1.6968),
        (154.373, d5, None),  # 5
        (74.521, 1.3, 1.6583),
        (14.139, 6.444, None),
        (-165.046, 1.2, 1.66608),
        (32.188, 0.1, None),
        (21.488, 3.5, 1.80518),  # 10
        (238.282, 2.0, None),
        (-33.43, 1.2, 1.6583),
        (2734.481, d13, None),
        (-69.231, 1.2, 1.6783),
        (-618.085, d15, None),  # 15
        (246.731, 2.5, 1.6172),
        (-30.782, 0.1, None),
        (17.982, 6.0, 1.51602),
        (-21.252, 2.0, 1.8075),
        (65.361, 8.5, None),  # 20
        (220.819, 4.0, 1.6783),
        (-22.561, 5.5, None),
        (-14.3, 2.0, 1.80518),
        (-23.891, d24, None),  # 24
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
