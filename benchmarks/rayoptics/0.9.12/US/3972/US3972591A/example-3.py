"""Zoom lens, 20 elements, 7.239 to 68.83 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d11, d17, d36
    1: (1.179, 68.564, 2.121, 9.306885),
    2: (15.005, 47.551, 9.308, 9.306837),
    3: (28.831, 12.458, 30.575, 9.306786),
}


def rows(d6, d11, d17, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (168.29, 1.7, 1.80518),  # 1
        (54.169, 0.78, None),
        (55.638, 9.0, 1.64),
        (-169.83, 0.2, None),
        (43.387, 6.0, 1.64),  # 5
        (164.541, d6, None),
        (414.98, 1.0, 1.713),
        (18.635, 5.2, None),
        (-31.727, 0.7, 1.6968),
        (19.199, 3.5, 1.80518),  # 10
        (102.561, d11, None),
        (200.58, 1.5, 1.80518),
        (42.381, 0.99, None),
        (46.967, 6.5, 1.64),
        (-38.752, 0.2, None),  # 15
        (36.555, 3.0, 1.6516),
        (108.907, d17, None),
        (-73.881, 0.7, 1.6516),
        (22.26, 2.3, 1.80518),
        (44.8785, 2.35, None),  # 20
        (0.0, 11.0, 1.63854),
        (0.0, 6.0, None),
        (21.144, 2.45, 1.762),
        (71.845, 1.4, None),
        (11.782, 3.62, 1.713),  # 25
        (32.121, 1.42, 1.80518),
        (8.3216, 6.18, None),
        (-13.972, 1.0, 1.7847),
        (53.881, 4.66, 1.6779),
        (-18.843, 0.5, None),  # 30
        (133.88, 1.84, 1.66446),
        (-31.226, 0.1, None),
        (22.425, 1.89, 1.589),
        (315.807, 1.2, None),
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
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:11]))
out["f_c"] = focal_length(build(table[11:17]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
