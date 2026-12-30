"""Telephoto lens, 11 elements, 97.9641 to 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d14, d19
    1: (14.2425, 3.353, 17.7216, 33.66938),
    2: (15.4313, 4.1777, 14.4709, 34.90671),
    3: (20.2231, 3.353, 9.6792, 35.72771),
}


def rows(d8, d11, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (64.7809, 7.4227, 1.60311),  # 1
        (-294.1265, 0.2018, None),
        (46.7129, 6.8041, 1.497),
        (165.2799, 2.8866, None),
        (-430.2552, 3.299, 1.64769),  # 5
        (41.6846, 2.4741, None),
        (57.1426, 5.3608, 1.497),
        (-1693.4893, d8, None),
        (-92.0511, 3.5876, 1.8044),
        (-46.4336, 2.8866, 1.51633),  # 10
        (70.1068, d11, None),
        (587.6749, 3.5052, 1.7495),
        (-51.8366, 2.4742, 1.51454),
        (29.6134, d14, None),
        (48.4709, 3.299, 1.7725),  # 15
        (-56.7397, 1.2367, None),
        (-51.4269, 1.2371, 1.60342),
        (27.7018, 2.8866, 1.58913),
        (-366.8054, d19, None),  # 19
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
out["fg5"] = focal_length(build(table[8:11]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
