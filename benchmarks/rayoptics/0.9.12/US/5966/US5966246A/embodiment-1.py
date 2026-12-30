"""Zoom lens for television cameras, 29 elements, 4.88 to 48.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 0.24  # no value depends on it

POSITIONS = {  # d21, d28, d31, d52
    1: (0.953, 34.903, 13.204, 5.642352),
    2: (27.951, 6.736, 14.373, 5.63572),
    3: (41.108, 6.959, 0.994, 5.625962),
}


def rows(d21, d28, d31, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (62.154, 2.5, 1.816),  # 1
        (32.258, 13.73, None),
        (89.37, 2.1, 1.883),
        (38.064, 16.24, None),
        (-83.546, 1.9, 1.72),  # 5
        (304.2, 0.12, None),
        (76.401, 7.12, 1.80518),
        (-1540.007, 4.16, None),
        (-145.948, 5.19, 1.497),
        (-65.835, 8.51, None),  # 10
        (2839.145, 1.9, 1.84666),
        (60.408, 0.48, None),
        (65.422, 9.34, 1.5924),
        (-112.229, 0.12, None),
        (245.698, 9.1, 1.497),  # 15
        (-49.902, 1.9, 1.56883),
        (-144.647, 0.12, None),
        (134.028, 7.53, 1.43387),
        (-77.558, 0.12, None),
        (61.674, 4.14, 1.801),  # 20
        (154.5, d21, None),
        (34.672, 0.95, 1.7725),
        (12.333, 5.77, None),
        (-100.16, 0.95, 1.83481),
        (37.683, 2.34, None),  # 25
        (23.16, 3.41, 1.80518),
        (506.292, 1.21, 1.804),
        (57.05, d28, None),
        (-26.976, 0.9, 1.7725),
        (42.731, 2.3, 1.84666),  # 30
        (-275.74, d31, None),
        (0.0, 2.65, None),
        (-92.079, 3.7, 1.48749),
        (-41.825, 0.12, None),
        (125.05, 3.4, 1.51742),  # 35
        (-249.99, 0.12, None),
        (112.852, 6.8, 1.60342),
        (-29.412, 1.25, 1.804),
        (-89.986, 34.1, None),
        (31.423, 6.35, 1.48749),  # 40
        (-76.023, 0.12, None),
        (100.189, 4.4, 1.51633),
        (-57.118, 1.3, 1.834),
        (22.198, 2.21, None),
        (32.093, 9.55, 1.48749),  # 45
        (-17.168, 1.25, 1.83481),
        (-45.544, 0.61, None),
        (90.415, 7.1, 1.48749),
        (-27.814, 5.0, None),
        (0.0, 30.0, 1.60342),  # 50
        (0.0, 16.2, 1.51633),
        (0.0, d52, None),  # 52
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
out["fg1"] = focal_length(build(table[0:21]))
out["fg1a"] = focal_length(build(table[0:8]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
