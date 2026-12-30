"""Zoom projection lens, 1.3 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 98.53  # of the object

POSITIONS = {  # d6, d12, d15, d17
    1: (0.469, 0.386, 0.147, 0.306),
    2: (0.398, 0.266, 0.213, 0.432),
    3: (0.331, 0.072, 0.278, 0.626),
}


def rows(d6, d12, d15, d17):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (2.255, 0.255, 1.51633),  # 1
        (-12.731, 0.006, None),
        (1.831, 0.053, 1.58913),
        (0.74, 0.35, None),
        (-1.515, 0.046, 1.72342),  # 5
        (1.784, d6, None),
        (-4.838, 0.148, 1.883),
        (-1.574, 0.006, None),
        (1.349, 0.179, 1.83481),
        (30.617, 0.307, None),  # 10
        (-10.274, 0.042, 1.48749),
        (1.378, d12, None),
        (1.236, 0.031, 1.834),
        (0.623, 0.232, 1.713),
        (-3.246, d15, None),  # 15
        (1.365, 0.031, 1.80518),
        (0.832, d17, None),
        (-0.706, 0.045, 1.84666),
        (2.437, 0.261, 1.603),
        (-1.037, 0.006, None),  # 20
        (6.626, 0.209, 1.804),
        (-1.686, 0.006, None),
        (2.398, 0.185, 1.84666),
        (-17.51, 0.334, None),
        (0.0, 1.047, 1.5168),  # 25
        (0.0, -0.01110296, None),  # 26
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
