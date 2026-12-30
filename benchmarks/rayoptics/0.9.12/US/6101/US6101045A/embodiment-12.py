"""Zoom lens, 16 elements, 103 to 388 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d20, d26
    1: (7.107, 59.218, 5.596, 25.493, 49.852702),
    2: (50.107, 29.111, 35.703, 17.297, 58.055184),
    3: (79.402, 11.93, 52.884, 0.8, 74.566631),
}


def rows(d6, d10, d14, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (167.916, 2.746, 1.80518),  # 1
        (107.289, 0.01, 1.514),
        (107.289, 7.24, 1.48749),
        (-354.482, 0.2, None),
        (112.116, 4.983, 1.48749),  # 5
        (438.989, d6, None),
        (-126.463, 1.423, 1.805),
        (35.938, 2.415, None),
        (39.795, 3.592, 1.78472),
        (315.0, d10, None),  # 10
        (-199.356, 1.593, 1.84666),
        (156.117, 2.574, None),
        (165.707, 5.289, 1.60729),
        (-58.284, d14, None),
        (68.284, 6.45, 1.51728),  # 15
        (-46.789, 0.01, 1.514),
        (-46.789, 1.361, 1.8075),
        (-99.502, 0.2, None),
        (42.106, 1.5, 1.48749),
        (112.634, d20, None),  # 20
        (121.357, 1.169, 1.781),
        (28.75, 1.262, None),
        (109.922, 1.097, 1.7725),
        (29.324, 0.01, 1.514),
        (29.324, 3.197, 1.7985),  # 25
        (63.152, d26, None),  # 26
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
