"""Projection zoom lens, 13 elements, 1 to 1.2043 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d26
    1: (0.259, 0.514, 0.049, 0.1878427),
    2: (0.197, 0.402, 0.223, 0.187929),
    3: (0.148, 0.287, 0.386, 0.1881268),
}


def rows(d6, d12, d15, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (2.587, 0.204, 1.8061),  # 1
        (-38.599, 0.007, None),
        (1.907, 0.082, 1.62041),
        (0.669, 0.291, None),
        (-1.676, 0.075, 1.497),  # 5
        (0.997, d6, None),
        (1.242, 0.187, 1.74077),
        (-2.62, 0.072, None),
        (-0.955, 0.052, 1.84666),
        (-2.456, 0.006, None),  # 10
        (-4.424, 0.127, 1.7432),
        (-1.11, d12, None),
        (1.997, 0.228, 1.713),
        (-0.812, 0.052, 1.64769),
        (13.325, d15, None),  # 15
        (4.201, 0.067, 1.84666),
        (1.109, 0.223, None),
        (-0.49, 0.086, 1.84666),
        (-0.598, 0.006, None),
        (18.073, 0.41, 1.62041),  # 20
        (-0.657, 0.063, 1.84666),
        (-1.208, 0.006, None),
        (3.033, 0.233, 1.84666),
        (-3.13, 0.299, None),
        (0.0, 1.15, 1.51633),  # 25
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
