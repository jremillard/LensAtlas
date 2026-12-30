"""Zoom lens with wide-angle attachment, 22 elements, 3.789 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 0.19  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-200.0, 2.0, 1.60311),  # 1
    (34.419, 9.817, None),
    (131.918, 1.72, 1.80518),
    (55.365, 8.5, 1.64),
    (-198.061, 0.1, None),  # 5
    (43.354, 5.0, 1.64),
    (94.875, 1.038, None),
    (104.043, 0.7, 1.713),
    (19.844, 3.2, None),
    (-38.74, 0.7, 1.7725),  # 10
    (36.985, 2.3, None),
    (-101.786, 0.7, 1.72342),
    (16.543, 4.5, 1.7847),
    (-72.304, 41.044, None),
    (-27.427, 0.6, 1.7859),  # 15
    (24.284, 2.5, 1.7552),
    (-199.487, 3.916, None),
    (-319.952, 0.6, 1.69895),
    (276.454, 2.5, 1.6968),
    (-33.288, 0.1, None),  # 20
    (224.854, 1.5, 1.64),
    (-59.96, 0.7, None),
    (0.0, 11.0, 1.63854),
    (0.0, 5.5, None),
    (21.7, 3.15, 1.757),  # 25
    (65.65, 0.1, None),
    (11.5, 3.88, 1.713),
    (36.0, 1.59, 1.80518),
    (8.13, 6.29, None),
    (-13.8, 1.72, 1.7847),  # 30
    (49.46, 3.9, 1.6779),
    (-18.866, 1.76, None),
    (137.39, 2.36, 1.66446),
    (-31.92, 0.1, None),
    (21.42, 1.8, 1.5927),  # 35
    (1051.429, 1.2, None),
    (0.0, 6.8, 1.63854),
    (0.0, 8.496338, None),  # 38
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["fg1"] = focal_length(build(ROWS[0:2]))
print(json.dumps(out))
