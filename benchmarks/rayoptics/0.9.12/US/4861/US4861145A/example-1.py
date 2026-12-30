"""Zoom lens, 15 elements, 36 to 131 mm, f/4.33 to 5.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d26, d28
    1: (0.844, 23.404, 5.808, 7.064, 33.539),
    2: (12.585, 12.791, 3.531, 9.342, 43.166),
    3: (23.156, 2.548, 3.024, 9.848, 51.263),
}


def rows(d5, d14, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (237.379, 1.6, 1.80518),  # 1
        (60.13, 6.7, 1.58913),
        (-145.218, 0.2, None),
        (38.181, 4.1, 1.64),
        (109.906, d5, None),  # 5
        (99.716, 1.2, 1.7725),
        (16.875, 5.6, None),
        (-50.155, 1.3, 1.7725),
        (656.049, 0.2, None),
        (25.518, 4.2, 1.5927),  # 10
        (-59.831, 0.8, None),
        (-35.009, 1.1, 1.7725),
        (20.273, 2.7, 1.74077),
        (158.762, d14, None),
        (52.227, 1.9, 1.6968),  # 15
        (-1999.496, 0.2, None),
        (19.087, 3.3, 1.72),
        (106.255, 1.2, None),
        (-44.144, 4.0, 1.7552),
        (34.707, 0.8, None),  # 20
        (112.149, 4.3, 1.5168),
        (-29.261, d22, None),
        (38.873, 5.1, 1.56732),
        (-23.429, 2.0, None),
        (-18.39, 1.2, 1.834),  # 25
        (-68.335, d26, None),
        (-14.278, 1.6, 1.834),
        (-19.211, d28, None),  # 28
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
print(json.dumps(out))
