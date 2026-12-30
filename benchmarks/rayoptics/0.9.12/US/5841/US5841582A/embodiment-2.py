"""Zoom lens for photographic printers, 11 elements, 34.63 to 133.41 mm, f/6.2 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d12, d15, d26
    1: (421.865, 1.65, 69.353, 6.627, 65.48843),
    2: (426.959, 9.42, 30.073, 5.409, 93.0353),
    3: (395.684, 14.077, 6.708, 1.973, 146.2045),
}


def rows(d5, d12, d15, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (109.054, 2.5, 1.80518),  # 1
        (49.767, 13.76, 1.48749),
        (-196.098, 0.3, None),
        (45.891, 10.0, 1.6228),
        (2243.591, d5, None),  # 5
        (0.0, 1.5, 1.618),
        (25.224, 6.65, None),
        (-58.166, 1.68, 1.80235),
        (57.792, 3.98, None),
        (50.437, 6.78, 1.71736),  # 10
        (-29.005, 1.25, 1.80235),
        (572.906, d12, None),
        (-35.852, 1.25, 1.65016),
        (128.177, 3.75, 1.71736),
        (-47.547, d15, None),  # 15
        (44.451, 4.55, 1.62588),
        (-117.38, 8.75, None),
        (-56.552, 1.5, 1.7495),
        (22.86, 8.75, 1.497),
        (-22.872, 3.1, None),  # 20
        (-17.391, 1.63, 1.801),
        (-32.257, 0.5, None),
        (-127.432, 8.0, 1.54072),
        (-23.364, 0.0, None),
        (0.0, 45.0, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
