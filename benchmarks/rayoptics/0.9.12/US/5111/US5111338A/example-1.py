"""Zoom lens, 15 elements, 28.95 to 135.89 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20, d23, d29
    1: (38.1, 0.9, 16.58, 8.224128),
    2: (8.09, 5.15, 10.98, 39.105837),
    3: (1.01, 11.52, 2.58, 85.425838),
}


def rows(d8, d20, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (92.43, 4.62, 1.69895),  # 1
        (348.33, 0.18, None),
        (40.72, 1.8, 1.834),
        (28.22, 7.68, None),
        (1199.63, 1.8, 1.8061),  # 5
        (25.48, 6.75, None),
        (29.28, 3.23, 1.72825),
        (52.34, d8, None),
        (54.62, 2.68, 1.51633),
        (-746.51, 0.1, None),  # 10
        (25.99, 3.46, 1.51633),
        (103.73, 0.1, None),
        (21.21, 3.13, 1.51633),
        (66.09, 1.99, None),
        (0.0, 2.09, None),  # 15
        (-82.56, 2.3, 1.77258),
        (-34.23, 1.0, 1.72342),
        (18.55, 1.88, None),
        (165.34, 3.3, 1.56384),
        (-29.27, d20, None),  # 20
        (65.37, 2.68, 1.53172),
        (-55.79, 1.0, 1.79952),
        (-222.98, d23, None),
        (120.21, 5.17, 1.64769),
        (-30.4, 0.87, None),  # 25
        (-30.62, 1.2, 1.7859),
        (-506.09, 3.25, None),
        (-35.44, 1.5, 1.7859),
        (-169.87, d29, None),  # 29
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
