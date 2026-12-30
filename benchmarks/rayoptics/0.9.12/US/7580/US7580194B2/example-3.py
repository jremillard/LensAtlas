"""Zoom projection lens, 9 elements, 20.36 to 24.39 mm, f/2.6 to 2.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19, d22
    1: (11.21369, 22.67, 0.0686552),
    2: (3.715894, 25.6951, 0.06186808),
}


def rows(d8, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (80.25, 3.411, 1.744),  # 1
        (287.724, 0.17, None),
        (52.611, 4.564, 1.5156),
        (15.069, 8.849, None),
        (-83.909, 1.5, 1.5186),  # 5
        (24.937, 4.564, None),
        (25.01, 3.269, 1.6444),
        (50.419, d8, None),
        (63.44, 3.286, 1.6457),
        (-76.309, 0.17, None),  # 10
        (20.649, 3.413, 1.6204),
        (74.946, 7.751, None),
        (0.0, 1.069, None),
        (-23.785, 2.57, 1.7552),
        (27.534, 0.758, None),  # 15
        (-270.785, 3.711, 1.6672),
        (-20.648, 0.17, None),
        (31.581, 2.991, 1.6361),
        (-50.572, d19, None),
        (0.0, 1.05, 1.5069),  # 20
        (0.0, 1.85, None),
        (0.0, d22, None),  # 22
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
out["f_1_8"] = focal_length(build(table[0:8]))
out["f_9_19"] = focal_length(build(table[8:19]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
