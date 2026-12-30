"""Microscope built into a smartphone, 1x, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.074  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-21.4, 0.234, -0.158, 0.0875, -0.0319, 0.00902, -0.00154, 0.0),
    4: (-2.03, 0.283, -0.301, 0.0521, 0.0744, -0.0549, 0.0117, 0.0),
    5: (-3.57, 0.287, -0.331, 0.262, -0.185, 0.00669, 0.00612, 0.0),
    6: (0.307, 0.0683, -0.0854, 0.088, -0.0225, -0.184, -0.00237, 0.0),
    7: (2.99, 0.181, -0.0973, -0.281, 0.137, 0.299, -0.868, 0.0),
    8: (8.25, 0.346, 0.129, -2.01, 1.92, 18.2, -62.5, 0.0),
    9: (-2.3, -0.181, -1.74, 4.21, -12.4, 2.5, -2.41, 0.0),
    10: (-30.0, -0.0662, -1.34, 3.4, 3.53, -19.6, -0.602, 0.0),
    11: (-30.0, -0.0358, -0.19, 0.268, 4.47, 10.2, -56.6, 0.0),
    12: (0.0861, 0.0295, 0.0366, 0.374, -0.34, -0.722, 5.84, 0.0),
    14: (-2.35, -0.0186, -0.0814, -0.0746, -0.11, -0.0627, -0.11, -0.251),
    15: (1.0, -0.125, -0.154, -0.0252, -0.0149, -0.254, -0.342, 1.58),
    16: (0.479, -0.0981, -0.111, -0.0356, 0.0238, 0.222, 0.209, -0.167),
    17: (1.0, 0.0393, -0.0443, 0.00125, 0.0161, 0.0064, 0.0299, -0.0146),
    18: (-9.88, -0.0992, 0.162, -0.0881, 0.023, -0.0184, 0.00652, 0.00343),
    19: (-1.09, -0.0386, 0.0329, -0.00299, 0.0107, -0.000928, -0.000782, 0.0),
    20: (-7.55, -0.0367, 0.011, -0.00238, 0.000284, 1.02e-05, -5.54e-06, 0.0),
    21: (-5.54, -0.0263, 0.0038, -0.000851, 6.95e-05, 3.6e-07, -1.55e-07, 0.0),
    22: (-4.1, -0.0158, -0.000724, 4.03e-05, 3.68e-06, 1.29e-06, 0.0, 0.0),
    23: (-4.1, -0.021, -0.000157, 4.25e-05, 8.96e-06, 2.59e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.075, 1.52),  # 1
    (0.0, 0.3, None),
    (-1.6779, 0.25, 1.54),
    (1.8692, 0.335, None),
    (0.86207, 0.445, 1.54),  # 5
    (1.8657, 0.225, None),
    (2.681, 0.245, 1.63),
    (3.9062, 0.26, None),
    (-1.5649, 0.15, 1.63),
    (38.911, 0.065, None),  # 10
    (6.4516, 0.495, 1.54),
    (-0.93458, 0.175, None),
    (0.0, 0.5, None),
    (2.079, 0.403, 1.54),
    (-30.488, 0.419, None),  # 15
    (-3.6765, 0.3, 1.63),
    (-22.321, 0.383, None),
    (-1.5625, 0.583, 1.53),
    (-1.3106, 0.05, None),
    (1.4577, 0.373, 1.53),  # 20
    (0.96154, 0.239, None),
    (0.95238, 0.46, 1.53),
    (1.1779, 1.0, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.389, None),  # 25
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
