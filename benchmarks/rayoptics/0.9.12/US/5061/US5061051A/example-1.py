"""Zoom lens, 15 elements, 11.34 to 86.31 mm, f/1.25 to 1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.57  # no value depends on it

POSITIONS = {  # d5, d10, d12, d30
    1: (1.18, 30.0237, 3.6964, 8.278137),
    2: (20.2392, 8.7747, 5.8862, 8.21077),
    3: (30.96, 3.0437, 0.8964, 8.126524),
}


def rows(d5, d10, d12, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (132.272, 1.6, 1.84666),  # 1
        (48.294, 8.5, 1.6968),
        (-241.338, 0.2, None),
        (40.997, 5.2, 1.713),
        (123.046, d5, None),  # 5
        (75.702, 0.9, 1.7725),
        (14.803, 5.5, None),
        (-20.006, 0.8, 1.6968),
        (20.006, 3.1, 1.84666),
        (-293.424, d10, None),  # 10
        (-20.563, 1.0, 1.6968),
        (-187.854, d12, None),
        (-127.624, 3.2, 1.60311),
        (-33.771, 0.2, None),
        (459.074, 5.7, 1.60311),  # 15
        (-30.235, 3.7, None),
        (49.673, 5.3, 1.713),
        (-74.095, 2.0, None),
        (-35.05, 1.2, 1.84666),
        (-352.5, 0.2, None),  # 20
        (26.427, 4.1, 1.51633),
        (81.849, 13.93, None),
        (57.744, 3.0, 1.48749),
        (-70.704, 0.2, None),
        (24.596, 1.0, 1.834),  # 25
        (11.598, 2.57, None),
        (13.649, 5.8, 1.51633),
        (-233.203, 5.0, None),
        (0.0, 5.1, 1.51633),
        (0.0, d30, None),  # 30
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
out["f_g3"] = focal_length(build(table[10:12]))
out["f_g4"] = focal_length(build(table[12:16]))
out["f_g5"] = focal_length(build(table[16:28]))
out["f_g51"] = focal_length(build(table[16:22]))
out["f_g52"] = focal_length(build(table[22:28]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
