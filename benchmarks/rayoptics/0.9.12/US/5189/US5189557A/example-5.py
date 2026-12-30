"""Zoom lens, 19 elements, 36 to 342.03 mm, f/3.4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d29, d34
    1: (2.51, 37.04, 3.41, 18.37, 16.35, 41.03182),
    2: (48.55, 14.23, 15.47, 7.11, 21.04, 57.826125),
    3: (72.81, 3.24, 20.8, 1.98, 1.36, 87.98489),
}


def rows(d5, d13, d19, d22, d29, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (150.465, 3.0, 1.834),  # 1
        (75.765, 9.0, 1.497),
        (-554.123, 0.2, None),
        (72.396, 6.8, 1.497),
        (675.476, d5, None),  # 5
        (2263.624, 1.9, 1.83481),
        (28.724, 6.4, None),
        (-88.074, 1.5, 1.804),
        (88.753, 1.0, None),
        (48.351, 5.5, 1.84666),  # 10
        (-55.339, 0.8, None),
        (-50.526, 1.5, 1.804),
        (92.11, d13, None),
        (0.0, 1.0, None),
        (82.762, 3.3, 1.60311),  # 15
        (-73.207, 0.2, None),
        (35.639, 5.2, 1.48749),
        (-69.026, 1.5, 1.84666),
        (201.032, d19, None),
        (-45.209, 1.5, 1.70154),  # 20
        (36.385, 3.8, 1.84666),
        (368.288, d22, None),
        (-93.903, 3.6, 1.5725),
        (-34.464, 0.2, None),
        (172.252, 3.5, 1.56384),  # 25
        (-85.584, 0.2, None),
        (47.027, 7.0, 1.497),
        (-33.516, 1.8, 1.834),
        (-2606.961, d29, None),
        (384.741, 1.5, 1.804),  # 30
        (49.296, 2.0, None),
        (262.625, 1.5, 1.7725),
        (94.644, 3.0, 1.80518),
        (0.0, d34, None),  # 34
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
