"""Miniature camera lens, 7 elements, 5.398 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.89537, -0.0019726, 0.054299, -0.1142, 0.15194, -0.12713, 0.067076, -0.021631, 0.0038938, -0.00030048),
    2: (-84.702, 0.0082439, 0.012584, -0.065116, 0.10755, -0.094247, 0.048457, -0.014606, 0.0023683, -0.00015835),
    3: (-3.4527, -0.060243, 0.020915, 0.037203, -0.048648, 0.031644, -0.0118, 0.002477, -0.00027042, 1.1922e-05),
    4: (2.4097, -0.063156, 0.10441, -0.36052, 0.93284, -1.4314, 1.3369, -0.74649, 0.22909, -0.029671),
    5: (-37.026, -0.036901, 0.06057, -0.18904, 0.27718, -0.23829, 0.12087, -0.035081, 0.005371, -0.00033637),
    6: (-90.087, -0.036418, 0.050459, -0.094417, 0.069058, -0.008212, -0.020104, 0.013785, -0.0036434, 0.00035115),
    7: (45.339, -0.079954, 0.089394, -0.13086, 0.1168, -0.062302, 0.022445, -0.0054899, 0.00079592, -4.9643e-05),
    8: (19.68, -0.075896, 0.07851, -0.12141, 0.1191, -0.07328, 0.0286, -0.006682, 0.0008422, -4.4076e-05),
    9: (-9.4993, -0.092346, 0.12848, -0.16517, 0.14623, -0.091146, 0.037522, -0.0096607, 0.0014006, -8.6299e-05),
    10: (-7.2571, -0.18973, 0.15154, -0.11473, 0.067418, -0.028514, 0.0078927, -0.0013123, 0.00011751, -4.3322e-06),
    11: (-2.1973, -0.076169, 0.012102, -0.011599, 0.0050429, -0.00087884, 5.4168e-05, 2.4695e-06, -4.7761e-07, 1.7338e-08),
    12: (-22.55, 0.060735, -0.061104, 0.017612, -0.00070124, -0.00079223, 0.00021218, -2.4746e-05, 1.4194e-06, -3.2611e-08),
    13: (14.267, -0.18933, 0.088564, -0.020493, 0.0027877, -0.00022989, 1.1149e-05, -2.779e-07, 1.8066e-09, 3.5491e-11),
    14: (-14.523, -0.10088, 0.043319, -0.010283, 0.0013667, -9.099e-05, 7.355e-07, 3.0058e-07, -1.8102e-08, 3.3592e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.034, 0.977, 1.5267),  # 1
    (5.351, 0.165, None),
    (3.648, 0.275, 1.67),
    (2.983, 0.447, None),
    (17.834, 0.28, 1.67),  # 5
    (12.892, 0.06, None),
    (15.322, 0.367, 1.5346),
    (38.685, 0.532, None),
    (8.0, 0.376, 1.5661),
    (3.598, 0.149, None),  # 10
    (2.258, 0.576, 1.5346),
    (-39.485, 0.472, None),
    (-15.741, 0.44, 1.5346),
    (2.345, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.364, None),  # 16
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
