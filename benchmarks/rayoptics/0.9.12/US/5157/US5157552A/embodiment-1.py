"""Reproduction lens, 9 elements, 30.2 to 70.004 mm, f/7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 30.5467  # of the object

POSITIONS = {  # d6, d10, d18
    1: (18.0, 2.5, 69.099),
    2: (28.099, 13.961, 47.5347),
    3: (15.731, 40.702, 33.16044),
}


def rows(d6, d10, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (72.0, 1.0, 1.84666),  # 1
        (24.311, 1.0, None),
        (25.169, 3.2, 1.5168),
        (-68.396, 0.12, None),
        (76.939, 3.0, 1.5168),  # 5
        (-33.858, d6, None),
        (-32.474, 1.0, 1.67003),
        (22.14, 0.5, None),
        (23.953, 2.0, 1.7552),
        (146.58, d10, None),  # 10
        (41.112, 1.8, 1.713),
        (-104.579, 0.1, None),
        (16.92, 1.93, 1.67),
        (32.034, 1.0, None),
        (19.5, 2.5, 1.84666),  # 15
        (10.872, 0.7, None),
        (14.962, 1.87, 1.5168),
        (28.99, d18, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
