"""Zoom lens, 24 elements, 72.5 to 195 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d20, d25, d45
    1: (0.15, 11.6, 31.55, 6.29, 52.86378),
    2: (11.76, 12.71, 23.97, 1.16, 52.861852),
    3: (21.05, 28.25, 0.15, 0.15, 52.850279),
}


def rows(d8, d13, d20, d25, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (208.784, 3.0, 1.80518),  # 1
        (99.862, 0.19, None),
        (100.245, 8.93, 1.497),
        (-1100.443, 0.15, None),
        (112.074, 6.54, 1.497),  # 5
        (1249.374, 0.15, None),
        (92.103, 7.22, 1.497),
        (1027.264, d8, None),
        (593.222, 1.5, 1.51633),
        (152.422, 1.32, None),  # 10
        (482.806, 3.25, 1.84666),
        (-250.113, 1.5, 1.62299),
        (94.822, d13, None),
        (261.447, 1.4, 1.7725),
        (41.132, 4.57, None),  # 15
        (-125.838, 1.4, 1.48749),
        (44.165, 4.62, 1.84666),
        (777.63, 2.9, None),
        (-52.946, 1.4, 1.69895),
        (-227.139, d20, None),  # 20
        (-8791.826, 2.89, 1.7725),
        (-108.787, 0.15, None),
        (76.95, 6.39, 1.497),
        (-55.536, 1.45, 1.834),
        (-362.335, d25, None),  # 25
        (56.128, 3.72, 1.84666),
        (243.845, 1.0, None),
        (0.0, 9.68, None),
        (54.942, 3.44, 1.804),
        (334.92, 0.0, None),  # 30
        (334.92, 1.08, 1.80518),
        (19.586, 0.0, None),
        (19.586, 6.99, 1.60311),
        (-470.04, 2.58, None),
        (141.442, 1.4, 1.834),  # 35
        (44.284, 2.28, None),
        (-116.282, 1.4, 1.61772),
        (24.567, 4.0, 1.84666),
        (41.388, 4.15, None),
        (103.965, 9.35, 1.6393),  # 40
        (-24.368, 0.15, None),
        (-24.765, 1.2, 1.83481),
        (-61.808, 12.91, None),
        (60.361, 5.5, 1.7725),
        (170.89, d45, None),  # 45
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
