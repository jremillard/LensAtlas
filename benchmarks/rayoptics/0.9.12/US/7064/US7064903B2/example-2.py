"""Zoom lens, 20 elements, 1 to 12.6 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 18
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d17, d39
    1: (0.01, 4.95, 0.22, 0.575229),
    2: (3.11, 1.41, 0.65, 0.589581),
    3: (4.86, 0.16, 0.15, 0.574417),
}


def rows(d7, d14, d17, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (56.805, 0.24, 1.76859),  # 1
        (9.4, 1.22, 1.48915),
        (-46.355, 0.69, None),
        (11.809, 0.94, 1.62287),
        (-46.632, 0.02, None),  # 5
        (5.792, 0.71, 1.65425),
        (13.718, d7, None),
        (12.305, 0.11, 1.88814),
        (2.16, 0.36, None),
        (12.728, 0.09, 1.80811),  # 10
        (4.616, 0.49, None),
        (-2.008, 0.09, 1.77621),
        (5.476, 0.34, 1.93306),
        (-5.07, d14, None),
        (-2.817, 0.1, 1.77621),  # 15
        (3.149, 0.4, 1.81265),
        (-84.53, d17, None),
        (0.0, 0.3, None),
        (-15.978, 0.33, 1.60718),
        (-3.874, 0.02, None),  # 20
        (7.271, 0.13, 1.88815),
        (3.922, 0.61, 1.48915),
        (-7.297, 0.04, None),
        (6.591, 0.74, 1.48915),
        (-2.556, 0.13, 1.88815),  # 25
        (44.549, 0.03, None),
        (8.397, 0.6, 1.57047),
        (-3.868, 2.76, None),
        (27.097, 0.11, 1.85482),
        (4.091, 0.38, None),  # 30
        (-10.246, 0.31, 1.48915),
        (-4.059, 0.02, None),
        (3.677, 0.45, 1.48915),
        (-11.096, 0.18, None),
        (4.62, 0.2, 1.51825),  # 35
        (9.914, 0.54, None),
        (0.0, 3.23, 1.60718),
        (0.0, 1.74, 1.51825),
        (0.0, d39, None),  # 39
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
