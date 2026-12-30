"""Zoom lens, 12 elements, 14.36 to 40.82 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d10, d27
    1: (1.54, 14.78, 5.404571),
    2: (10.21, 9.64, 5.403642),
    3: (15.34, 0.98, 5.407358),
}


def rows(d5, d10, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (109.05, 2.0, 1.80518),  # 1
        (36.607, 7.95, 1.58913),
        (-96.757, 0.12, None),
        (27.396, 4.95, 1.58913),
        (116.339, d5, None),  # 5
        (5301.223, 0.95, 1.62299),
        (11.157, 3.71, None),
        (-18.029, 0.95, 1.51633),
        (15.033, 2.55, 1.80518),
        (82.686, d10, None),  # 10
        (33.586, 2.3, 1.58913),
        (-75.922, 4.43, None),
        (0.0, 7.5, 1.51633),
        (0.0, 2.5, None),
        (0.0, 1.0, None),  # 15
        (17.676, 3.57, 1.7725),
        (148.995, 1.25, None),
        (-24.104, 4.05, 1.84666),
        (31.936, 4.54, None),
        (94.976, 4.33, 1.53172),  # 20
        (-19.343, 1.06, None),
        (23.092, 3.58, 1.7725),
        (-43.434, 2.92, None),
        (-20.912, 0.92, 1.80518),
        (-91.507, 5.0, None),  # 25
        (0.0, 6.0, 1.51633),
        (0.0, d27, None),  # 27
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
