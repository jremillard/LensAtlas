"""Zoom lens, 20 elements, 7.238 to 68.79 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d11, d16, d35
    1: (1.0, 68.654, 2.006, 9.318555),
    2: (14.826, 47.639, 9.195, 9.318549),
    3: (28.652, 12.561, 30.446, 9.318333),
}


def rows(d6, d11, d16, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (191.7, 1.7, 1.80518),  # 1
        (58.385, 0.366, None),
        (62.232, 8.5, 1.64),
        (-168.79, 0.2, None),
        (43.4021, 6.5, 1.64),  # 5
        (207.42, d6, None),
        (267.23, 1.0, 1.713),
        (18.235, 5.3, None),
        (-29.654, 0.7, 1.6968),
        (18.9525, 4.5, 1.80518),  # 10
        (125.36, d11, None),
        (5852.3, 1.19, 1.80518),
        (43.22, 6.98, 1.64),
        (-37.9, 0.2, None),
        (38.2234, 3.71, 1.6516),  # 15
        (224.952, d16, None),
        (-60.061, 0.7, 1.6516),
        (21.63, 2.3, 1.80518),
        (50.002, 2.35, None),
        (0.0, 11.0, 1.63854),  # 20
        (0.0, 6.06, None),
        (21.63, 3.37, 1.762),
        (63.98, 2.62, None),
        (12.0776, 3.07, 1.713),
        (29.918, 1.83, 1.80518),  # 25
        (8.5258, 6.07, None),
        (-13.987, 1.0, 1.80518),
        (57.565, 3.96, 1.6779),
        (-19.74, 0.41, None),
        (117.089, 2.03, 1.66446),  # 30
        (-32.11, 0.1, None),
        (21.7328, 2.13, 1.58144),
        (-132.36, 1.2, None),
        (0.0, 6.8, 1.63854),
        (0.0, d35, None),  # 35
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
out["f_c"] = focal_length(build(table[11:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
