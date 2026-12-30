"""Zoom lens, 8 elements, 36 to 68.2 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (39.46, 4.65, 42.47969),
    2: (14.69, 7.5, 50.28313),
    3: (0.7, 10.84, 58.67035),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (241.252, 4.2, 1.66998),  # 1
        (-202.85, 0.1, None),
        (-3617.179, 2.0, 1.78831),
        (27.121, 9.93, None),
        (31.809, 3.3, 1.80518),  # 5
        (43.503, d6, None),
        (39.369, 4.5, 1.6779),
        (1799.033, 0.15, None),
        (27.633, 3.6, 1.67),
        (81.582, 5.0, None),  # 10
        (-95.559, 3.74, 1.75),
        (24.342, 3.0, None),
        (321.805, 3.2, 1.77551),
        (-40.404, d14, None),
        (107.066, 3.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
out["f_g1"] = focal_length(build(table[0:6]))
out["f_g2"] = focal_length(build(table[6:14]))
out["f_g3"] = focal_length(build(table[14:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
