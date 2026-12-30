"""Zoom lens, 13 elements, 8.71863 to 24.81217 mm, f/0.979. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (1.296, 14.343, 9.9, 7.949547),
    2: (9.511, 9.478, 6.55, 7.949693),
    3: (14.394, 1.245, 9.9, 7.951997),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (112.031, 2.0, 1.8051),  # 1
        (37.259, 7.52, 1.5891),
        (-76.41, 0.12, None),
        (25.085, 4.51, 1.6229),
        (67.908, d5, None),  # 5
        (-953.365, 0.9, 1.5891),
        (11.473, 3.2, None),
        (-19.418, 0.72, 1.5891),
        (14.172, 2.69, 1.8051),
        (72.777, d10, None),  # 10
        (27.542, 2.68, 1.5891),
        (-107.516, d12, None),
        (0.0, 2.5, None),
        (33.893, 2.24, 1.7725),
        (-8678.084, 0.1, None),  # 15
        (21.228, 2.65, 1.7725),
        (-317.316, 1.13, None),
        (-17.769, 5.03, 1.8051),
        (17.058, 3.86, None),
        (84.743, 5.22, 1.7725),  # 20
        (-15.369, 0.07, None),
        (14.317, 4.68, 1.7725),
        (-21.145, 0.6, 1.8051),
        (67.665, d24, None),  # 24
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
out["f_b"] = focal_length(build(table[5:10]))
out["f_c"] = focal_length(build(table[10:12]))
out["f_d"] = focal_length(build(table[13:24]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
