"""Zoom lens, 11 elements, 1 to 1.587 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d20
    1: (1.3174, 0.0237, 1.510315),
    2: (0.3328, 0.0786, 1.984642),
}


def rows(d6, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (5.6713, 0.0814, 1.72),  # 1
        (1.1523, 0.3255, None),
        (-24.6163, 0.1546, 1.80518),
        (-2.0972, 0.0081, None),
        (-2.2618, 0.061, 1.50137),  # 5
        (2.7085, d6, None),
        (3.2343, 0.0814, 1.72),
        (0.7385, 0.3836, 1.6485),
        (-1.4136, 0.0765, None),
        (1.3889, 0.0651, 1.72342),  # 10
        (0.661, d11, None),
        (0.6548, 0.1111, 1.804),
        (7.0504, 0.0598, None),
        (-0.9411, 0.0468, 1.744),
        (0.8609, 0.3999, 1.66998),  # 15
        (-0.9236, 0.05, None),
        (6.3609, 0.0614, 1.78472),
        (0.8373, 0.0618, None),
        (-48.3564, 0.0822, 1.58913),
        (-1.0554, d20, None),  # 20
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
out["f_I"] = focal_length(build(table[0:6]))
out["f_III"] = focal_length(build(table[11:20]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
