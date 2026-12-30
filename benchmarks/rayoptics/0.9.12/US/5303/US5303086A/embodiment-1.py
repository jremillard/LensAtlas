"""Zoom lens for measuring light in a photo printer, with a close-up lens, f/2 to 2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 0.91  # no value depends on it

POSITIONS = {  # d4, d9, d14, d16, d30
    1: (15.86, 1.75, 29.99, 4.39, 21.02298),
    2: (0.5, 18.99, 9.44, 7.71, 20.98652),
    3: (0.5, 31.62, 2.91, 1.6, 21.05017),
}


def rows(d4, d9, d14, d16, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (130.52, 6.95, 1.59143),  # 1
        (-93.963, 0.79, None),
        (-75.188, 2.45, 1.81264),
        (-137.43, d4, None),
        (103.56, 1.78, 1.79191),  # 5
        (48.17, 9.0, 1.59143),
        (-130.9, 0.3, None),
        (41.58, 4.95, 1.57088),
        (102.56, d9, None),
        (102.56, 0.82, 1.72341),  # 10
        (17.996, 4.95, None),
        (-22.222, 0.82, 1.72341),
        (19.881, 3.87, 1.81262),
        (-243.36, d14, None),
        (-33.898, 0.82, 1.72794),  # 15
        (-342.06, d16, None),
        (253.16, 7.55, 1.76167),
        (-30.918, 6.7, None),
        (-106.38, 6.75, 1.59143),
        (-44.002, 1.44, None),  # 20
        (-17.361, 5.52, 1.81264),
        (-27.175, 13.8, None),
        (-175.0, 1.3, 1.81264),
        (38.61, 1.62, None),
        (170.63, 4.35, 1.62286),  # 25
        (-33.784, 0.2, None),
        (34.247, 6.59, 1.48915),
        (-34.247, 7.0, None),
        (0.0, 21.0, 1.51825),
        (0.0, d30, None),  # 30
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
out["fg_1"] = focal_length(build(table[0:4]))
out["fg_2"] = focal_length(build(table[4:9]))
out["fg_3"] = focal_length(build(table[9:14]))
out["fg_4"] = focal_length(build(table[14:16]))
out["fg_5"] = focal_length(build(table[16:28]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
