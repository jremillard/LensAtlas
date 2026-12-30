"""Zoom lens, 17 elements, 36 to 131 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d26, d29, d31
    1: (1.83, 27.14, 1.76, 2.5, 48.589188),
    2: (16.13, 12.84, 10.0, 8.55, 48.596117),
    3: (28.2, 0.77, 14.19, 16.44, 48.585751),
}


def rows(d5, d13, d26, d29, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (138.348, 2.5, 1.80518),  # 1
        (59.235, 8.6, 1.60311),
        (-708.983, 0.12, None),
        (57.659, 5.7, 1.6968),
        (265.892, d5, None),  # 5
        (323.585, 1.5, 1.883),
        (22.256, 4.88, None),
        (-70.172, 1.2, 1.804),
        (54.05, 3.04, None),
        (41.696, 5.0, 1.80518),  # 10
        (-41.442, 0.87, None),
        (-34.082, 1.2, 1.79952),
        (-721.294, d13, None),
        (99.974, 3.5, 1.67003),
        (-80.231, 1.2, 1.804),  # 15
        (-187.247, 1.5, None),
        (0.0, 0.5, None),
        (62.327, 2.5, 1.713),
        (117.949, 0.12, None),
        (31.707, 3.3, 1.62004),  # 20
        (74.67, 0.12, None),
        (25.329, 6.8, 1.51742),
        (-197.354, 5.5, 1.84666),
        (18.719, 5.12, None),
        (65.205, 3.4, 1.66672),  # 25
        (-48.987, d26, None),
        (-32.563, 1.2, 1.7725),
        (3199.093, 3.1, 1.57957),
        (-37.012, d29, None),
        (-71.021, 2.8, 1.58913),  # 30
        (-41.935, d31, None),  # 31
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
print(json.dumps(out))
