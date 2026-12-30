"""Telephoto lens, 17 elements, 132 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d13, d19, d31
    1: (1e10, 36.78, 3.0, 1.0, 70.248902),
    2: (1604.3, 41.3, 3.0, 1.0, 70.248902),
    3: (593.56, 49.95, 3.0, 1.0, 70.248902),
    4: (316.76, 32.89, 9.3, 3.1, 70.248902),
    5: (314.05, 34.79, 9.51, 3.28, 67.988902),
    6: (313.53, 35.37, 9.58, 3.31, 67.308902),
    7: (316.39, 33.85, 9.4, 3.08, 69.228902),
    8: (318.25, 32.25, 9.24, 2.9, 71.168902),
}


def rows(d6, d13, d19, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (603.179, 2.3, 1.80518),  # 1
        (56.533, 5.99, None),
        (125.548, 5.18, 1.58913),
        (-293.229, 0.1, None),
        (55.238, 6.97, 1.7725),  # 5
        (-371.69, d6, None),
        (148.723, 1.6, 1.83481),
        (21.693, 4.64, None),
        (-50.9, 1.5, 1.713),
        (20.659, 5.79, 1.80518),  # 10
        (-52.173, 0.15, None),
        (-51.078, 1.5, 1.83481),
        (193.337, d13, None),
        (52.475, 4.59, 1.64769),
        (-46.239, 1.15, None),  # 15
        (-27.162, 1.7, 1.84666),
        (-169.834, 0.1, None),
        (43.266, 2.7, 1.6968),
        (117.995, d19, None),
        (57.079, 3.34, 1.7725),  # 20
        (-709.565, 0.1, None),
        (37.173, 8.5, 1.6935),
        (-38.382, 2.0, 1.71736),
        (-1225.402, 3.92, None),
        (232.987, 1.7, 1.834),  # 25
        (15.101, 6.46, 1.51454),
        (-101.687, 0.14, None),
        (131.0, 3.48, 1.68893),
        (-35.057, 1.36, None),
        (-20.254, 1.5, 1.83481),  # 30
        (-84.899, d31, None),  # 31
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_7"] = magnification(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_8"] = magnification(lens)
print(json.dumps(out))
