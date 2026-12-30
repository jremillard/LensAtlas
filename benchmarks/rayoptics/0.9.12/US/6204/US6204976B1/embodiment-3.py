"""Projection zoom lens, 12 elements, 1 to 1.2067 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d13, d24
    1: (0.229, 0.445, 0.166, 0.03016251),
    2: (0.166, 0.335, 0.339, 0.03117326),
    3: (0.116, 0.22, 0.505, 0.0293792),
}


def rows(d6, d10, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (9.078, 0.158, 1.7725),  # 1
        (-4.275, 0.004, None),
        (12.521, 0.041, 1.48749),
        (0.833, 0.376, None),
        (-1.024, 0.041, 1.53172),  # 5
        (1.727, d6, None),
        (9.101, 0.19, 1.7433),
        (-1.518, 0.004, None),
        (1.164, 0.152, 1.8061),
        (5.808, d10, None),  # 10
        (9.235, 0.12, 1.713),
        (-1.177, 0.031, 1.84666),
        (-2.647, d13, None),
        (1.361, 0.031, 1.84666),
        (0.915, 0.338, None),  # 15
        (-0.567, 0.041, 1.84666),
        (1.902, 0.291, 1.60311),
        (-0.762, 0.004, None),
        (4.857, 0.182, 1.84666),
        (-2.201, 0.004, None),  # 20
        (2.254, 0.243, 1.8061),
        (-5.337, 0.226, None),
        (0.0, 0.883, 1.51633),
        (0.0, d24, None),  # 24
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
out["f_group_2"] = focal_length(build(table[6:10]))
out["f_group_3"] = focal_length(build(table[10:13]))
out["f_group_4"] = focal_length(build(table[13:24]))
print(json.dumps(out))
