"""Zoom lens, 9 elements, 28.8 to 44 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (19.829, 37.18298),
    2: (10.707, 41.99104),
    3: (2.04, 48.97034),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (73.187, 3.6, 1.58913),  # 1
        (339.741, 0.1, None),
        (90.633, 1.6, 1.8061),
        (19.167, 7.46, None),
        (-400.0, 1.6, 1.64),  # 5
        (49.487, 3.26, None),
        (34.0, 3.0, 1.80518),
        (94.65, d8, None),
        (81.015, 3.0, 1.7725),
        (-66.82, 2.03, None),  # 10
        (21.5, 7.0, 1.65844),
        (94.396, 1.99, None),
        (-62.9, 4.28, 1.84666),
        (21.928, 3.59, None),
        (-350.0, 2.6, 1.58267),  # 15
        (-31.044, 0.1, None),
        (-250.0, 3.16, 1.51633),
        (-28.889, d18, None),  # 18
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:8]))
out["f_b"] = focal_length(build(table[8:18]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
