"""Projection zoom lens, 14 elements, 1 to 2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9, d11, d16, d28
    1: (0.0475, 0.0915, 1.1259, 0.0812, 0.0007551193),
    2: (0.5584, 0.1009, 0.6033, 0.0836, 0.000572872),
    3: (1.0962, 0.129, 0.0572, 0.0638, 0.0004066361),
}


def rows(d5, d9, d11, d16, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (2.1667, 0.0484, 1.8044),  # 1
        (0.9901, 0.2014, 1.62299),
        (5.3427, 0.0047, None),
        (1.0698, 0.14, 1.48749),
        (1.8177, d5, None),  # 5
        (3.1758, 0.039, 1.7432),
        (1.0562, 0.0885, None),
        (-3.2217, 0.0562, 1.56732),
        (0.7381, d9, None),
        (0.9637, 0.0779, 1.7552),  # 10
        (5.0182, d11, None),
        (0.8226, 0.0526, 1.72825),
        (0.6002, 0.1314, 1.48749),
        (-1.1992, 0.0047, None),
        (0.5072, 0.0898, 1.48749),  # 15
        (4.0537, d16, None),
        (-1.4134, 0.0468, 1.804),
        (25.3845, 0.0638, None),
        (-0.6841, 0.039, 1.60342),
        (-0.6219, 0.0173, None),  # 20
        (0.4732, 0.0717, 1.80518),
        (0.298, 0.0396, None),
        (8.9972, 0.039, 1.65844),
        (0.4593, 0.0396, None),
        (0.486, 0.0605, 1.713),  # 25
        (-709196.4, 0.6627, None),
        (0.0, 0.0468, 1.50847),
        (0.0, d28, None),  # 28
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
