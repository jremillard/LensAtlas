"""Zoom lens, 14 elements, 81.002 to 194.441 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d25
    1: (3.923, 37.211, 12.0, 45.86482),
    2: (26.143, 22.926, 4.065, 45.86476),
    3: (40.223, 1.197, 11.713, 45.86466),
}


def rows(d5, d10, d13, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (302.52, 3.0, 1.80518),  # 1
        (99.733, 6.03, 1.58913),
        (-276.288, 0.1, None),
        (87.859, 4.89, 1.58913),
        (1521.034, d5, None),  # 5
        (-249.143, 1.6, 1.713),
        (58.335, 2.97, None),
        (-75.381, 1.6, 1.713),
        (40.008, 4.19, 1.80518),
        (370.373, d10, None),  # 10
        (104.198, 1.6, 1.64769),
        (36.578, 6.44, 1.58913),
        (-129.164, d13, None),
        (38.933, 4.44, 1.51633),
        (196.561, 0.2, None),  # 15
        (50.74, 2.52, 1.51633),
        (88.08, 9.11, None),
        (-665.751, 9.7, 1.74),
        (87.891, 29.98, None),
        (149.168, 3.12, 1.60729),  # 20
        (-65.259, 3.59, None),
        (-26.327, 1.5, 1.6935),
        (237.16, 0.1, None),
        (59.971, 3.97, 1.60729),
        (-164.859, d25, None),  # 25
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
