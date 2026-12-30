"""Zoom lens, 11 elements, 1 to 1.456 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (1.1828, 0.0322, 1.530558),
    2: (0.4084, 0.0846, 1.932922),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (2.7119, 0.0817, 1.713),  # 1
        (1.2463, 0.3876, None),
        (-37.0068, 0.2185, 1.80518),
        (-2.6686, 0.0613, 1.50137),
        (1.3744, d5, None),  # 5
        (3.0705, 0.4624, 1.68893),
        (0.9025, 0.364, 1.6516),
        (-1.6293, 0.0041, None),
        (1.3059, 0.0874, 1.72342),
        (0.6312, d10, None),  # 10
        (0.6471, 0.1144, 1.7859),
        (3.6198, 0.0609, None),
        (-1.0349, 0.0408, 1.697),
        (1.8342, 0.2749, 1.64769),
        (-1.2644, 0.1156, None),  # 15
        (4.3007, 0.0613, 1.78472),
        (0.9236, 0.0613, None),
        (-10.0803, 0.1021, 1.618),
        (-0.8906, d19, None),  # 19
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
