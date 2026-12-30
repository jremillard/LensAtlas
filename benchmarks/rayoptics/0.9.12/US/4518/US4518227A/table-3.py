"""Zoom lens, 21 elements, 7.286 to 56.7 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d12, d15, d36
    1: (1.038, 41.989, 2.97, 8.496913),
    2: (39.728, 3.681, 2.589, 8.496368),
}


def rows(d5, d12, d15, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (131.918, 1.72, 1.80518),  # 1
        (55.365, 8.5, 1.64),
        (-198.061, 0.1, None),
        (43.354, 5.0, 1.64),
        (94.875, d5, None),  # 5
        (104.043, 0.7, 1.713),
        (19.844, 3.2, None),
        (-38.74, 0.7, 1.7725),
        (36.985, 2.3, None),
        (-101.786, 0.7, 1.72342),  # 10
        (16.543, 4.5, 1.7847),
        (-72.304, d12, None),
        (-27.427, 0.6, 1.7859),
        (24.284, 2.5, 1.7552),
        (-199.487, d15, None),  # 15
        (-319.952, 0.6, 1.69895),
        (276.454, 2.5, 1.6968),
        (-33.288, 0.1, None),
        (224.854, 1.5, 1.64),
        (-59.96, 0.7, None),  # 20
        (0.0, 11.0, 1.63854),
        (0.0, 5.5, None),
        (21.7, 3.15, 1.757),
        (65.65, 0.1, None),
        (11.5, 3.88, 1.713),  # 25
        (36.0, 1.59, 1.80518),
        (8.13, 6.29, None),
        (-13.8, 1.72, 1.7847),
        (49.46, 3.9, 1.6779),
        (-18.866, 1.76, None),  # 30
        (137.39, 2.36, 1.66446),
        (-31.92, 0.1, None),
        (21.42, 1.8, 1.5927),
        (1051.429, 1.2, None),
        (0.0, 6.8, 1.63854),  # 35
        (0.0, d36, None),  # 36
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
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:12]))
out["fg3"] = focal_length(build(table[12:15]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
