"""Zoom lens, 14 elements, 100 to 150.15 mm, f/2.4 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d17, d23, d29
    1: (33.97, 17.54, 32.31, 2.93, 22.297011),
    2: (8.76, 42.76, 17.92, 17.32, 22.289986),
    3: (2.81, 48.71, 8.33, 26.91, 22.288926),
}


def rows(d8, d13, d17, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (172.84, 17.04, 1.7432),  # 1
        (-3756.301, 0.28, None),
        (238.065, 4.7, 1.48749),
        (62.862, 37.62, None),
        (-100.083, 4.41, 1.57099),  # 5
        (172.304, 1.25, None),
        (125.526, 5.88, 1.84666),
        (234.088, d8, None),
        (379.046, 7.35, 1.804),
        (-169.885, 0.44, None),  # 10
        (135.55, 9.7, 1.7432),
        (-91.631, 3.53, 1.7552),
        (403.913, d13, None),
        (-142.892, 3.53, 1.48749),
        (107.82, 2.49, None),  # 15
        (119.454, 5.29, 1.84666),
        (143.772, d17, None),
        (546.045, 15.2, 1.83481),
        (-103.896, 5.31, None),
        (-88.135, 5.29, 1.76182),  # 20
        (192.346, 6.57, None),
        (251.818, 24.1, 1.7432),
        (-137.445, d23, None),
        (472.968, 9.4, 1.7432),
        (-1071.045, 0.44, None),  # 25
        (191.838, 9.4, 1.7432),
        (472.256, 10.29, None),
        (0.0, 88.16, 1.51633),
        (0.0, d29, None),  # 29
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
