"""Zoom lens, 12 elements, 98 to 231.6 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d12, d21
    1: (671.688313, 2.34, 58.34, 156.6865),
    2: (651.928765, 20.84, 39.84, 177.6484),
    3: (628.907669, 37.84, 22.84, 200.1754),
    4: (611.2407, 56.34, 4.34, 217.1041),
}


def rows(d5, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (128.824, 2.6, 1.72825),  # 1
        (67.312, 13.5, 1.49782),
        (358.439, 0.1, None),
        (92.232, 8.5, 1.6935),
        (930.892, d5, None),  # 5
        (548.706, 1.6, 1.59319),
        (27.06, 7.0, None),
        (-440.63, 4.5, 1.71736),
        (-87.885, 1.6, 1.59319),
        (49.352, 2.0, None),  # 10
        (38.065, 5.2, 1.717),
        (119.535, d12, None),
        (64.566, 3.0, 1.49782),
        (0.0, 0.1, None),
        (36.401, 7.7, 1.49782),  # 15
        (55.012, 11.4, None),
        (101.943, 1.5, 1.79631),
        (37.651, 10.4, None),
        (65.962, 8.6, 1.5168),
        (-29.015, 5.6, 1.744),  # 20
        (-65.239, d21, None),  # 21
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:12]))
out["f_g3"] = focal_length(build(table[12:21]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
