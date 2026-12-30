"""Zoom lens, 13 elements, 1 to 5.52 mm, f/1.25 to 1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d13, d27
    1: (0.108, 2.625, 0.168, 1.128, 0.7738962),
    2: (1.722, 1.011, 1.077, 0.219, 0.7747826),
    3: (2.36, 0.373, 0.168, 1.128, 0.7794644),
}


def rows(d5, d10, d11, d13, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (9.49, 0.17, 1.80518),  # 1
        (3.589, 0.691, 1.62299),
        (-24.626, 0.016, None),
        (3.999, 0.425, 1.6968),
        (32.462, d5, None),  # 5
        (-11.112, 0.302, 1.84666),
        (-1.92, 0.106, 1.60311),
        (1.616, 0.236, None),
        (-1.678, 0.106, 1.7725),
        (28.879, d10, None),  # 10
        (0.0, d11, None),
        (6.278, 0.425, 1.51633),
        (-3.678, d13, None),
        (5.954, 0.319, 1.744),
        (-42.698, 0.221, None),  # 15
        (-2.175, 0.106, 1.84666),
        (-4.689, 0.016, None),
        (2.145, 0.414, 1.6968),
        (23.27, 0.79, None),
        (4.876, 0.117, 1.80518),  # 20
        (1.345, 0.237, None),
        (-130.44, 0.266, 1.51633),
        (-2.624, 0.016, None),
        (1.591, 0.446, 1.72),
        (-15.083, 0.212, None),  # 25
        (0.0, 0.585, 1.51633),
        (0.0, d27, None),  # 27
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
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:10]))
out["f_g3"] = focal_length(build(table[11:13]))
out["f_g4"] = focal_length(build(table[13:27]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
