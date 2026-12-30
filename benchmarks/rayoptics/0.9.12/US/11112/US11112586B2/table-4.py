"""Miniature camera lens, 7 elements, 4.53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0655, -0.0092732, -0.0015217, -0.0010093, -0.015081, 0.036298, -0.042423, 0.026721, -0.0086223, 0.001109),
    2: (-17.6712, -0.013713, 0.050764, -0.17506, 0.37934, -0.54096, 0.51654, -0.30912, 0.10215, -0.014046),
    3: (11.4973, 0.0012519, 0.088223, -0.39625, 0.96926, -1.5262, 1.5623, -0.98837, 0.34555, -0.050513),
    4: (-47.949, -0.061675, 0.17605, -0.44841, 0.78949, -0.98647, 0.91741, -0.61731, 0.25866, -0.047658),
    6: (-1.0933, -0.14837, 0.18219, -0.34113, 0.54, -0.49297, 0.22884, -0.062255, 0.033282, -0.014382),
    7: (0.2411, -0.069045, -0.034588, 0.40582, -1.78, 4.5977, -7.1231, 6.3321, -2.9154, 0.52308),
    8: (81.9506, 0.025882, -0.027219, 0.066269, -0.068364, -0.44459, 1.8633, -3.1328, 2.5561, -0.81483),
    9: (61.8922, 0.0041928, -0.05134, 0.46022, -2.244, 6.3167, -10.785, 11.044, -6.2403, 1.5156),
    10: (16.4407, -0.073641, -0.12033, 0.60738, -2.1204, 4.439, -6.073, 5.1973, -2.5672, 0.56763),
    11: (84.9091, -0.096401, 0.047989, -0.30476, 1.0244, -2.0272, 2.3592, -1.6157, 0.60193, -0.093026),
    12: (6.5087, -0.061492, -0.023196, -0.14283, 0.53443, -0.98868, 1.0405, -0.64677, 0.21957, -0.030841),
    13: (1.1635, 0.0086058, -0.043168, 0.048174, -0.040761, 0.024076, -0.010665, 0.0035515, -0.00073252, 6.4938e-05),
    14: (-0.0148, -0.082776, 0.041628, -0.011309, 0.0026586, -0.00052174, 7.344e-05, -6.6277e-06, 3.405e-07, -7.5664e-09),
    15: (-0.0073, -0.10452, 0.042762, -0.014263, 0.0032568, -0.00049945, 4.8703e-05, -2.773e-06, 7.9873e-08, -8.2658e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8706, 0.6855, 1.55),  # 1
    (7.5744, 0.0301, None),
    (7.3706, 0.3564, 1.55),
    (8.5667, 0.1131, None),
    (0.0, -0.0831, None),  # 5
    (3.0801, 0.235, 1.67),
    (2.1429, 0.1425, None),
    (9.4249, 0.4244, 1.54),
    (-10.8837, 0.3029, None),
    (-5.4339, 0.364, 1.67),  # 10
    (-12.0655, 0.221, None),
    (-10.4349, 0.5001, 1.65),
    (-3.4359, 0.7888, None),
    (-4.2225, 0.5695, 1.54),
    (3.3271, 0.2934, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.1963, None),  # 17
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
