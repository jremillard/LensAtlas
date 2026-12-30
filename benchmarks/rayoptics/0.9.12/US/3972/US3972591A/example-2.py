"""Zoom lens, 20 elements, 7.239 to 68.83 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d10, d16, d35
    1: (1.135, 66.848, 2.033, 9.304447),
    2: (14.961, 45.835, 9.22, 9.304411),
    3: (28.787, 10.742, 30.487, 9.304321),
}


def rows(d5, d10, d16, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (113.17, 1.7, 1.80518),  # 1
        (49.111, 8.7, 1.64),
        (-314.35, 0.2, None),
        (46.653, 6.0, 1.64),
        (184.659, d5, None),  # 5
        (226.12, 1.0, 1.713),
        (18.956, 5.2, None),
        (-32.642, 0.7, 1.6968),
        (18.272, 3.5, 1.80518),
        (76.2925, d10, None),  # 10
        (-155.74, 2.56, 1.80518),
        (58.649, 0.28, None),
        (67.677, 7.78, 1.64),
        (-33.25, 0.2, None),
        (35.292, 4.17, 1.6516),  # 15
        (264.487, d16, None),
        (-58.196, 0.7, 1.6516),
        (20.822, 2.3, 1.80518),
        (51.8332, 2.35, None),
        (0.0, 11.0, 1.63854),  # 20
        (0.0, 5.5, None),
        (22.253, 3.73, 1.744),
        (59.119, 1.9, None),
        (11.689, 3.71, 1.713),
        (33.562, 1.84, 1.80518),  # 25
        (8.2621, 5.41, None),
        (-13.651, 0.99, 1.7847),
        (50.924, 3.67, 1.6779),
        (-18.928, 0.19, None),
        (118.55, 1.84, 1.66446),  # 30
        (-32.295, 0.08, None),
        (20.755, 2.08, 1.58921),
        (-276.285, 1.26, None),
        (0.0, 6.8, 1.63854),
        (0.0, d35, None),  # 35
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
out["f_c"] = focal_length(build(table[10:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
