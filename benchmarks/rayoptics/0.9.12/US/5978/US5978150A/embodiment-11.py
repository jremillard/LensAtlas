"""Camera lens, 17 elements, 14.9 to 84.6 mm, f/2 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.74  # no value depends on it
DISTANCE = 692.653  # of the object

POSITIONS = {  # d7, d14, d19, d24, d31
    1: (0.668, 47.038, 2.969, 10.892, 36.436),
    2: (4.082, 41.533, 5.625, 10.327, 36.436),
    3: (10.156, 30.65, 11.733, 9.029, 36.436),
    4: (12.582, 25.725, 14.906, 8.354, 36.436),
    5: (16.897, 15.624, 22.254, 6.792, 36.436),
    6: (18.794, 10.498, 25.959, 6.315, 36.436),
}


def rows(d7, d14, d19, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.5168),  # 1
        (0.0, 2.0, None),
        (85.41, 1.5, 1.80518),
        (36.0, 6.5, 1.6935),
        (527.982, 0.2, None),  # 5
        (35.131, 4.5, 1.67025),
        (92.773, d7, None),
        (47.12, 1.2, 1.713),
        (17.401, 6.0, None),
        (-61.269, 1.1, 1.74443),  # 10
        (39.104, 0.2, None),
        (29.482, 5.0, 1.80518),
        (-57.0, 1.0, 1.713),
        (37.047, d14, None),
        (113.398, 2.7, 1.49782),  # 15
        (-23.5, 1.0, 1.80518),
        (-38.083, 0.2, None),
        (32.99, 2.6, 1.49782),
        (-171.883, d19, None),
        (40.14, 1.1, 1.62041),  # 20
        (19.46, 3.6, None),
        (-15.33, 1.1, 1.6228),
        (22.151, 2.6, 1.80384),
        (-395.459, d24, None),
        (-87.0, 3.0, 1.79668),  # 25
        (-39.074, 0.2, None),
        (142.592, 3.8, 1.49782),
        (-36.972, 0.2, None),
        (52.338, 6.5, 1.49782),
        (-19.939, 1.5, 1.80518),  # 30
        (-38.778, d31, None),  # 31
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["magnification_4"] = magnification(lens)
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["magnification_5"] = magnification(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
