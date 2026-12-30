"""Zoom lens, 9 elements, 1 to 2.36 mm, f/2.09 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d8, d9, d17, d19
    1: (0.17, 2.03, 1.15, 0.19, 0.4756346),
    2: (1.48, 0.73, 0.76, 0.58, 0.4707138),
    3: (1.95, 0.26, 0.27, 1.07, 0.4687693),
}


def rows(d2, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (17.554, 0.31, 1.51633),  # 1
        (263.217, d2, None),
        (2.789, 0.19, 1.804),
        (1.233, 0.44, None),
        (-42.527, 0.16, 1.804),  # 5
        (1.952, 0.17, None),
        (1.886, 0.41, 1.68893),
        (17.734, d8, None),
        (0.0, d9, None),
        (5.212, 0.31, 1.83481),  # 10
        (-5.212, 0.03, None),
        (1.251, 0.45, 1.713),
        (12.044, 0.03, None),
        (-14.574, 0.56, 1.84666),
        (0.93, 0.14, None),  # 15
        (3.101, 0.41, 1.804),
        (-3.1, d17, None),
        (0.0, 0.97, 1.51633),
        (0.0, d19, None),  # 19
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
out["fg1"] = focal_length(build(table[0:2]))
out["fg2"] = focal_length(build(table[2:8]))
out["fg3"] = focal_length(build(table[9:17]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
