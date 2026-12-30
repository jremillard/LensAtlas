"""Zoom projection lens, 1.25 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 83.2  # of the object

POSITIONS = {  # d6, d10, d13, d15
    1: (0.651, 0.457, 0.824, 0.037),
    2: (0.457, 0.308, 0.646, 0.557),
    3: (0.417, 0.339, 0.51, 0.702),
}


def rows(d6, d10, d13, d15):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (3.801, 0.212, 1.7725),  # 1
        (29.625, 0.007, None),
        (1.967, 0.082, 1.713),
        (0.883, 0.448, None),
        (-2.1, 0.063, 1.80518),  # 5
        (2.287, d6, None),
        (-6.162, 0.181, 1.804),
        (-1.962, 0.007, None),
        (2.991, 0.206, 1.80518),
        (-8.407, d10, None),  # 10
        (-4.169, 0.246, 1.51633),
        (-0.848, 0.061, 1.51742),
        (-2.263, d13, None),
        (20.331, 0.145, 1.48749),
        (-2.318, d15, None),  # 15
        (2.285, 0.043, 1.58144),
        (1.137, 0.256, None),
        (-0.812, 0.054, 1.80518),
        (2.354, 0.351, 1.618),
        (-1.231, 0.009, None),  # 20
        (8.077, 0.326, 1.60311),
        (-1.645, 0.009, None),
        (2.907, 0.238, 1.834),
        (-10.227, 0.57, None),
        (0.0, 1.298, 1.5168),  # 25
        (0.0, -0.00101515, None),  # 26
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
