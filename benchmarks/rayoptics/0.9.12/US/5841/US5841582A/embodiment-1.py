"""Zoom lens for photographic printers, 11 elements, 34.58 to 132.97 mm, f/6.2 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d12, d15, d26
    1: (421.954, 1.398, 69.487, 6.138, 66.75426),
    2: (427.004, 8.879, 30.009, 4.404, 95.31614),
    3: (395.892, 13.981, 6.796, 1.299, 147.7597),
}


def rows(d5, d12, d15, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (111.017, 2.5, 1.78472),  # 1
        (51.017, 13.76, 1.48749),
        (-210.049, 0.3, None),
        (46.068, 10.0, 1.6228),
        (1173.864, d5, None),  # 5
        (4601.926, 1.5, 1.618),
        (25.209, 6.65, None),
        (-60.038, 1.68, 1.80235),
        (57.765, 4.08, None),
        (51.585, 6.78, 1.71736),  # 10
        (-29.352, 1.25, 1.80235),
        (723.361, d12, None),
        (-35.369, 1.25, 1.65016),
        (126.739, 3.75, 1.71736),
        (-48.365, d15, None),  # 15
        (44.614, 4.55, 1.62588),
        (-111.616, 7.88, None),
        (-57.141, 1.5, 1.7495),
        (23.161, 8.75, 1.497),
        (-22.928, 3.1, None),  # 20
        (-17.279, 1.63, 1.801),
        (-31.359, 0.5, None),
        (-113.996, 8.0, 1.54072),
        (-23.332, 0.0, None),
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
