"""Zoom lens, 18 elements, 10.304 to 97.582 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.52  # no value depends on it

POSITIONS = {  # d6, d13, d14, d21
    1: (0.5, 55.797, 15.245, 2.528),
    2: (40.523, 15.774, 4.749, 13.024),
    3: (53.897, 2.4, 4.829, 12.944),
}


def rows(d6, d13, d14, d21):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (421.79, 3.0, 1.7552),  # 1
        (64.47, 1.8, None),
        (69.282, 10.5, 1.691),
        (-453.14, 0.1, None),
        (64.47, 7.0, 1.691),  # 5
        (339.85, d6, None),
        (113.824, 1.2, 1.713),
        (17.278, 8.0, None),
        (-48.0, 1.0, 1.713),
        (25.664, 3.2, 1.7552),  # 10
        (69.282, 2.0, None),
        (37.585, 3.0, 1.7552),
        (79.431, d13, None),
        (0.0, d14, None),
        (1122.0, 2.0, 1.805518),  # 15
        (32.545, 8.0, 1.61272),
        (-57.46, 0.1, None),
        (99.283, 4.2, 1.713),
        (-172.776, 0.1, None),
        (127.721, 4.4, 1.713),  # 20
        (-68.293, d21, None),
        (-29.853, 1.0, 1.713),
        (20.834, 4.5, 1.7618),
        (227.11, 10.7, None),
        (-1729.0, 3.2, 1.691),  # 25
        (-35.737, 4.1, None),
        (112.204, 2.2, 1.80518),
        (32.315, 2.7, None),
        (82.939, 3.3, 1.4645),
        (-35.228, 0.1, None),  # 30
        (97.166, 4.1, 1.60311),
        (-22.386, 1.5, 1.80518),
        (-92.387, 28.53, None),  # 33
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
out["f_A"] = focal_length(build(table[0:6]))
out["f_B"] = focal_length(build(table[6:13]))
out["f_C"] = focal_length(build(table[14:21]))
out["f_D"] = focal_length(build(table[21:33]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
