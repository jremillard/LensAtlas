"""Zoom lens, 15 elements, 72.215 to 146.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d27
    1: (3.03, 21.948, 6.18, 38.53549),
    2: (13.83, 14.775, 2.552, 38.53572),
    3: (24.63, 0.218, 6.31, 38.53499),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (64.228, 1.8, 1.80518),  # 1
        (39.623, 6.0, 1.62299),
        (203.048, 0.1, None),
        (101.015, 3.5, 1.62299),
        (-1280.761, d5, None),  # 5
        (-348.604, 2.5, 1.80518),
        (-111.046, 2.0, None),
        (-160.931, 1.0, 1.6968),
        (53.766, 2.5, None),
        (-44.851, 1.0, 1.6968),  # 10
        (32.489, 2.5, 1.80518),
        (99.412, d12, None),
        (93.728, 3.5, 1.62299),
        (-39.182, 1.0, 1.80518),
        (-70.341, d15, None),  # 15
        (22.869, 3.8, 1.51112),
        (107.93, 0.2, None),
        (30.775, 3.8, 1.51112),
        (155.311, 3.4, None),
        (-282.485, 1.9, 1.71736),  # 20
        (29.142, 15.0, None),
        (51.265, 3.8, 1.54072),
        (-51.175, 2.4, None),
        (-17.964, 1.5, 1.7725),
        (279.981, 1.0, None),  # 25
        (69.907, 4.0, 1.5927),
        (-47.295, d27, None),  # 27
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
