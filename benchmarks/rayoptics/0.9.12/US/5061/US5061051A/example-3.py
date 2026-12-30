"""Zoom lens, 16 elements, 11.33 to 86.37 mm, f/1.25 to 2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.57  # no value depends on it

POSITIONS = {  # d5, d10, d13, d31
    1: (0.8, 31.7996, 3.1004, 8.25737),
    2: (21.1648, 8.5967, 5.9385, 8.187109),
    3: (32.62, 2.5075, 0.5725, 8.155037),
}


def rows(d5, d10, d13, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (165.674, 1.5, 1.84666),  # 1
        (48.86, 8.75, 1.713),
        (-151.311, 0.2, None),
        (38.828, 4.35, 1.713),
        (82.199, d5, None),  # 5
        (43.485, 0.7, 1.7725),
        (14.546, 5.4, None),
        (-18.923, 0.65, 1.6968),
        (18.923, 3.0, 1.84666),
        (-2509.856, d10, None),  # 10
        (-22.894, 0.75, 1.7725),
        (149.356, 1.75, 1.84666),
        (-149.356, d13, None),
        (-150.0, 3.0, 1.58913),
        (-38.988, 0.2, None),  # 15
        (2553.39, 5.55, 1.6968),
        (-29.439, 2.9, None),
        (38.471, 5.4, 1.6968),
        (-98.922, 2.3, None),
        (-33.126, 1.0, 1.84666),  # 20
        (311.144, 0.2, None),
        (24.513, 4.3, 1.48749),
        (74.317, 12.56, None),
        (54.705, 3.5, 1.48749),
        (-54.705, 0.2, None),  # 25
        (26.949, 0.8, 1.834),
        (11.749, 2.54, None),
        (14.263, 6.4, 1.51633),
        (-74.465, 5.0, None),
        (0.0, 5.1, 1.51633),  # 30
        (0.0, d31, None),  # 31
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
out["f_g3"] = focal_length(build(table[10:13]))
out["f_g4"] = focal_length(build(table[13:17]))
out["f_g5"] = focal_length(build(table[17:29]))
out["f_g51"] = focal_length(build(table[17:23]))
out["f_g52"] = focal_length(build(table[23:29]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
