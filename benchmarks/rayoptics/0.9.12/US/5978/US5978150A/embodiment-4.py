"""Zoom lens for near objects at a fixed distance, 19 elements, 14.822 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.74  # no value depends on it
DISTANCE = 692.709  # of the object

POSITIONS = {  # d7, d14, d19, d25, d34
    1: (0.217, 48.036, 0.682, 6.695, 40.455),
    2: (4.092, 42.185, 2.862, 6.492, 40.455),
    3: (9.879, 31.772, 8.939, 5.041, 40.455),
    4: (12.473, 26.755, 11.827, 4.576, 40.455),
    5: (16.532, 17.278, 19.067, 2.752, 40.455),
    6: (19.5, 9.038, 25.922, 1.171, 40.455),
}


def rows(d7, d14, d19, d25, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.5168),  # 1
        (0.0, 2.0, None),
        (80.51, 1.5, 1.80518),
        (38.0, 6.5, 1.65844),
        (1802.123, 0.2, None),  # 5
        (34.821, 4.5, 1.65844),
        (83.618, d7, None),
        (59.592, 1.2, 1.74443),
        (20.038, 5.0, None),
        (-115.363, 1.1, 1.744),  # 10
        (38.407, 0.2, None),
        (25.647, 4.4, 1.7552),
        (-200.0, 1.0, 1.74443),
        (27.251, d14, None),
        (82.598, 2.7, 1.49782),  # 15
        (-25.722, 1.0, 1.80518),
        (-41.18, 0.2, None),
        (31.84, 2.6, 1.49782),
        (-215.76, d19, None),
        (283.979, 2.4, 1.80518),  # 20
        (-20.0, 1.0, 1.62041),
        (30.863, 3.0, None),
        (-14.764, 1.0, 1.62374),
        (18.102, 2.5, 1.7552),
        (119.685, d25, None),  # 25
        (-39.262, 2.0, 1.79668),
        (-29.508, 0.2, None),
        (-79.596, 1.0, 1.80518),
        (26.918, 4.7, 1.49782),
        (-29.535, 0.2, None),  # 30
        (65.246, 3.3, 1.49782),
        (-56.668, 0.2, None),
        (52.11, 4.3, 1.49782),
        (-39.485, d34, None),  # 34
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
out["bf_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["bf_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["bf_4"] = focus(lens)
out["magnification_4"] = magnification(lens)
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["bf_5"] = focus(lens)
out["magnification_5"] = magnification(lens)
table = rows(*POSITIONS[6])
lens = build(table, distance=DISTANCE)
out["bf_6"] = focus(lens)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
