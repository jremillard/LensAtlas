"""Zoom lens, 11 elements, 1 to 1.589 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (1.258, 0.0288, 1.537961),
    2: (0.2649, 0.0912, 2.012106),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (5.254, 0.0815, 1.72342),  # 1
        (1.1981, 0.3014, None),
        (-64.0574, 0.1935, 1.80518),
        (-1.7706, 0.0611, 1.51118),
        (2.17, d5, None),  # 5
        (4.3124, 0.0815, 1.72),
        (1.2007, 0.4016, 1.6485),
        (-1.4631, 0.0766, None),
        (1.1928, 0.0652, 1.72342),
        (0.6313, d10, None),  # 10
        (0.6403, 0.0978, 1.804),
        (3.7617, 0.057, None),
        (-0.8881, 0.0468, 1.744),
        (0.5475, 0.4244, 1.67003),
        (-0.8106, 0.0815, None),  # 15
        (3.7634, 0.0615, 1.78472),
        (0.842, 0.0619, None),
        (3.9741, 0.0823, 1.58921),
        (-1.5948, d19, None),  # 19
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
out["f_I"] = focal_length(build(table[0:5]))
out["f_II"] = focal_length(build(table[5:10]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["f_III"] = None  # this program cannot calculate it
print(json.dumps(out))
