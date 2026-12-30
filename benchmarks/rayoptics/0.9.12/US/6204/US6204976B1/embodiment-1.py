"""Projection zoom lens, 13 elements, 1 to 1.1989 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d26
    1: (0.228, 0.266, 0.034, 0.1932197),
    2: (0.18, 0.175, 0.173, 0.193936),
    3: (0.144, 0.083, 0.301, 0.1935566),
}


def rows(d6, d12, d15, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (5.584, 0.173, 1.7725),  # 1
        (-5.584, 0.007, None),
        (2.823, 0.05, 1.48749),
        (0.778, 0.312, None),
        (-1.225, 0.043, 1.71736),  # 5
        (1.811, d6, None),
        (-64.977, 0.16, 1.84666),
        (-1.631, 0.007, None),
        (1.163, 0.185, 1.834),
        (89.027, 0.21, None),  # 10
        (24.256, 0.04, 1.48749),
        (1.073, d12, None),
        (0.945, 0.04, 1.84666),
        (0.663, 0.217, 1.48749),
        (-2.115, d15, None),  # 15
        (1.291, 0.032, 1.84666),
        (0.816, 0.27, None),
        (-0.546, 0.047, 1.84666),
        (4.097, 0.276, 1.58913),
        (-0.757, 0.007, None),  # 20
        (21.038, 0.242, 1.7725),
        (-1.347, 0.007, None),
        (4.006, 0.188, 1.84666),
        (-4.006, 0.288, None),
        (0.0, 1.109, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
out["f_group_1"] = focal_length(build(table[0:6]))
out["f_group_2"] = focal_length(build(table[6:12]))
out["f_group_3"] = focal_length(build(table[12:15]))
out["f_group_4"] = focal_length(build(table[15:26]))
print(json.dumps(out))
