"""Zoom lens, 14 elements, 8.75 to 66.61 mm, f/1.25 to 2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (0.935, 24.675, 1.4803, 5.420182),
    2: (15.9408, 5.8191, 5.3304, 5.419548),
    3: (24.382, 2.3036, 0.4051, 5.422583),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (71.227, 1.4, 1.80518),  # 1
        (32.93, 7.5, 1.51633),
        (-144.362, 0.2, None),
        (30.433, 4.8, 1.60311),
        (178.698, d5, None),  # 5
        (38.078, 0.7, 1.7725),
        (11.706, 3.85, None),
        (-13.895, 0.65, 1.713),
        (13.895, 2.3, 1.84666),
        (224.97, d10, None),  # 10
        (-23.302, 0.7, 1.6968),
        (-183.085, d12, None),
        (166.853, 4.8, 1.6968),
        (-19.644, 6.0, None),
        (30.518, 4.0, 1.713),  # 15
        (-59.257, 1.6, None),
        (-21.792, 0.8, 1.84666),
        (-99.134, 0.2, None),
        (19.453, 2.5, 1.51633),
        (34.393, 12.5, None),  # 20
        (31.417, 3.3, 1.51633),
        (-31.417, 0.2, None),
        (21.608, 0.7, 1.834),
        (8.3, 1.2, None),
        (9.631, 4.6, 1.58913),  # 25
        (-1139.758, 2.32, None),
        (0.0, 5.66, 1.51633),
        (0.0, d28, None),  # 28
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:10]))
out["f_g3"] = focal_length(build(table[10:12]))
out["f_g4"] = focal_length(build(table[12:14]))
out["f_g5"] = focal_length(build(table[14:26]))
out["f_g51"] = focal_length(build(table[14:20]))
out["f_g52"] = focal_length(build(table[20:26]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
