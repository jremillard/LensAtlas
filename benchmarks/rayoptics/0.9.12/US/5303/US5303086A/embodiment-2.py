"""Zoom lens for measuring light in a photo printer, with a close-up lens, f/1.81 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 0.84  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d33
    1: (14.65, 1.25, 29.36, 4.39, 15.65412),
    2: (1.0, 18.32, 9.1, 7.58, 15.66409),
    3: (1.0, 30.86, 2.85, 1.29, 15.65857),
}


def rows(d5, d10, d15, d17, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (-512.82, 4.5, 1.59143),  # 1
        (-152.32, 0.19, None),
        (227.06, 7.49, 1.59143),
        (-114.29, 3.59, 1.79191),
        (-251.22, d5, None),  # 5
        (103.56, 1.78, 1.79191),
        (48.17, 9.0, 1.59143),
        (-130.9, 0.1, None),
        (37.244, 5.0, 1.59143),
        (76.046, d10, None),  # 10
        (102.56, 0.82, 1.72341),
        (17.996, 4.95, None),
        (-22.222, 0.82, 1.72341),
        (19.881, 3.87, 1.81262),
        (-243.36, d15, None),  # 15
        (-33.898, 0.82, 1.72794),
        (-342.06, d17, None),
        (78.431, 5.54, 1.69416),
        (-37.645, 3.55, None),
        (-126.58, 4.65, 1.62509),  # 20
        (-56.735, 2.19, None),
        (-17.794, 2.9, 1.72794),
        (-34.722, 11.0, None),
        (0.0, 5.0, 1.64128),
        (-35.842, 2.04, None),  # 25
        (-125.79, 1.29, 1.81264),
        (38.615, 0.99, None),
        (71.429, 6.2, 1.59143),
        (-38.95, 0.1, None),
        (28.09, 4.0, 1.59143),  # 30
        (-209.81, 5.0, None),
        (0.0, 21.0, 1.51825),
        (0.0, d33, None),  # 33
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
out["fg_1"] = focal_length(build(table[0:5]))
out["fg_2"] = focal_length(build(table[5:10]))
out["fg_3"] = focal_length(build(table[10:15]))
out["fg_4"] = focal_length(build(table[15:17]))
out["fg_5"] = focal_length(build(table[17:31]))
print(json.dumps(out))
