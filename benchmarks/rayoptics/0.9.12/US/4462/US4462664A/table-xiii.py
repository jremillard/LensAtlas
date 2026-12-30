"""Zoom lens, 14 elements, 51.5 to 195 mm, f/2.95 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d25
    1: (1.774, 47.246, 8.989, 38.86716),
    2: (12.804, 30.473, 4.084, 49.6851),
    3: (23.69, 15.272, 2.537, 55.76557),
    4: (28.07, 2.0, 0.5, 67.10448),
}


def rows(d5, d10, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (100.0, 2.0, 1.847),  # 1
        (61.777, 8.54, 1.487),
        (-139.015, 0.2, None),
        (57.007, 4.333, 1.487),
        (141.831, d5, None),  # 5
        (-219.606, 1.5, 1.773),
        (42.712, 4.608, None),
        (-50.056, 2.0, 1.697),
        (39.784, 4.992, 1.847),
        (-1453.3, d10, None),  # 10
        (93.289, 3.836, 1.805),
        (-218.835, 0.2, None),
        (37.17, 7.645, 1.487),
        (-60.263, 1.5, 1.847),
        (74.16, d15, None),  # 15
        (28.233, 5.691, 1.583),
        (161.805, 8.196, None),
        (41.946, 1.5, 1.847),
        (23.983, 1.133, None),
        (33.166, 4.571, 1.532),  # 20
        (-115.744, 11.0, None),
        (-18.977, 1.5, 1.834),
        (73.633, 0.505, None),
        (94.636, 5.041, 1.785),
        (-31.88, d25, None),  # 25
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
