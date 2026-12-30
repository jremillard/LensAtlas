"""Zoom lens, 14 elements, 81 to 194.44 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d25
    1: (3.54, 37.346, 12.0, 45.61221),
    2: (25.76, 23.061, 4.065, 45.61234),
    3: (39.84, 1.332, 11.713, 45.61281),
}


def rows(d5, d10, d13, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (299.582, 3.0, 1.80518),  # 1
        (99.34, 6.4, 1.58913),
        (-223.035, 0.1, None),
        (85.752, 4.89, 1.58913),
        (535.718, d5, None),  # 5
        (-303.748, 1.6, 1.713),
        (58.079, 2.97, None),
        (-74.086, 1.6, 1.713),
        (39.082, 4.19, 1.80518),
        (321.421, d10, None),  # 10
        (102.994, 1.6, 1.64769),
        (35.328, 6.44, 1.58913),
        (-129.625, d13, None),
        (38.933, 4.44, 1.51633),
        (196.503, 0.2, None),  # 15
        (50.668, 2.52, 1.51633),
        (88.204, 9.11, None),
        (-649.191, 9.79, 1.74),
        (87.775, 30.01, None),
        (150.725, 3.36, 1.60729),  # 20
        (-65.259, 3.59, None),
        (-26.416, 1.5, 1.6935),
        (223.506, 0.1, None),
        (62.316, 3.97, 1.60729),
        (-144.433, d25, None),  # 25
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
out["f_a"] = focal_length(build(table[13:19]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
