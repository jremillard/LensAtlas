"""Zoom lens, 14 elements, 28.85 to 97 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d25
    1: (0.63, 36.906, 48.71718),
    2: (0.63, 13.811, 70.52369),
    3: (32.397, 4.383, 70.52349),
}


def rows(d5, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (166.67, 1.7, 1.8052),  # 1
        (60.98, 8.2, 1.7495),
        (526.0, 0.1, None),
        (73.56, 4.7, 1.7495),
        (284.8, d5, None),  # 5
        (176.63, 1.5, 1.7495),
        (20.88, 8.3, None),
        (282.3, 3.94, 1.8052),
        (-55.56, 1.2, 1.7495),
        (55.58, 11.5, None),  # 10
        (27.23, 2.2, 1.8052),
        (30.16, d12, None),
        (29.9, 4.0, 1.5176),
        (-177.28, 0.1, None),
        (34.25, 4.0, 1.5176),  # 15
        (186.87, 0.1, None),
        (33.48, 4.5, 1.5176),
        (-40.0, 1.0, 1.7495),
        (50.61, 3.5, None),
        (-185.16, 2.0, 1.8052),  # 20
        (25.31, 2.0, None),
        (-1719.0, 3.0, 1.5176),
        (-30.41, 0.1, None),
        (57.53, 3.0, 1.5176),
        (-224.0, d25, None),  # 25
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
out["f_a"] = focal_length(build(table[0:5]))
out["f_b"] = focal_length(build(table[5:12]))
out["f_c"] = focal_length(build(table[12:25]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
