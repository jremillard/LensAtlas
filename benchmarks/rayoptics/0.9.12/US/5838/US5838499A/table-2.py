"""Zoom lens, 13 elements, 76.5 to 292 mm, f/4.32 to 5.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d19, d23
    1: (2.68087, 3.11277, 51.64913, 25.002, 43.127498),
    2: (14.29144, 8.21826, 37.94691, 21.98816, 55.243776),
    3: (30.56007, 12.08029, 20.92931, 18.8751, 65.953957),
    4: (59.96616, 10.42422, 3.8473, 8.20709, 85.692842),
    5: (72.63954, 4.33342, 3.9815, 1.49031, 100.970405),
}


def rows(d5, d9, d13, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (1123.1244, 1.8, 1.80384),  # 1
        (97.4547, 6.8, 1.49782),
        (-205.4845, 0.4, None),
        (86.0326, 5.3, 1.623741),
        (900.3396, d5, None),  # 5
        (-127.9906, 1.7, 1.79631),
        (47.2914, 2.0, None),
        (36.5856, 4.6, 1.6727),
        (345.3175, d9, None),
        (-65.2137, 1.5, 1.79631),  # 10
        (47.4724, 1.0, None),
        (58.2967, 4.2, 1.71736),
        (-98.7143, d13, None),
        (69.1437, 1.5, 1.69895),
        (45.3348, 5.4, 1.5168),  # 15
        (-60.3961, 0.2, None),
        (55.147, 5.8, 1.60311),
        (-40.8274, 1.4, 1.80384),
        (-2639.0837, d19, None),
        (375.9165, 2.3, 1.784702),  # 20
        (-73.2724, 3.8, None),
        (-63.9675, 1.5, 1.76684),
        (35.0298, d23, None),  # 23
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
