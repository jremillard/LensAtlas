"""Zoom projection lens, 12 elements, 25.82 to 33.56 mm, f/1.7 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d15, d17, d22, d26
    1: (7.78, 11.21, 5.18, 9.5, 0.37, 2.454722),
    2: (3.75, 8.26, 6.59, 9.67, 5.76, 2.460622),
    3: (0.71, 5.02, 8.3, 9.08, 10.92, 2.461634),
}


def rows(d8, d12, d15, d17, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (84.911, 5.07, 1.62299),  # 1
        (-270.889, 0.15, None),
        (51.492, 1.71, 1.60311),
        (22.39, 8.02, None),
        (-54.854, 1.32, 1.60311),  # 5
        (43.535, 6.69, None),
        (67.853, 1.95, 1.834),
        (151.344, d8, None),
        (876.002, 2.36, 1.834),
        (-66.859, 1.91, None),  # 10
        (-31.164, 1.01, 1.72825),
        (-41.1, d12, None),
        (34.251, 3.86, 1.72),
        (-138.888, 1.65, None),
        (0.0, d15, None),  # 15
        (66.903, 0.86, 1.51633),
        (21.836, d17, None),
        (-17.206, 1.17, 1.78472),
        (94.032, 7.11, 1.51633),
        (-21.71, 0.15, None),  # 20
        (-2571.385, 5.11, 1.6968),
        (-36.325, d22, None),
        (56.701, 4.24, 1.7859),
        (-280.783, 7.47, None),
        (0.0, 41.5, 1.62299),  # 25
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
