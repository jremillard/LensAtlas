"""Zoom projection lens, 1.27 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 83.25  # of the object

POSITIONS = {  # d6, d10, d13, d15
    1: (0.538, 0.453, 0.711, 0.037),
    2: (0.419, 0.223, 0.841, 0.256),
    3: (0.31, 0.169, 0.726, 0.535),
}


def rows(d6, d10, d13, d15):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (3.87, 0.23, 1.7725),  # 1
        (-194.005, 0.007, None),
        (2.816, 0.082, 1.497),
        (0.831, 0.449, None),
        (-1.96, 0.063, 1.80518),  # 5
        (2.113, d6, None),
        (-8.948, 0.181, 1.834),
        (-2.055, 0.007, None),
        (4.377, 0.288, 1.80518),
        (-5.214, d10, None),  # 10
        (-5.406, 0.221, 1.56384),
        (-1.111, 0.061, 1.51742),
        (-3.004, d13, None),
        (9.745, 0.17, 1.48749),
        (-1.733, d15, None),  # 15
        (1.499, 0.043, 1.54814),
        (0.902, 0.27, None),
        (-0.764, 0.054, 1.80518),
        (1.919, 0.379, 1.618),
        (-1.175, 0.009, None),  # 20
        (4.782, 0.377, 1.618),
        (-1.605, 0.009, None),
        (4.237, 0.203, 1.80518),
        (-9.346, 0.57, None),
        (0.0, 1.297, 1.5168),  # 25
        (0.0, 0.0009727056, None),  # 26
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
