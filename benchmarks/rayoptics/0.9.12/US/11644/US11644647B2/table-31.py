"""Miniature camera lens, 7 elements, 4.489 mm, f/2.039. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0403, -0.0033, -0.0288, 0.0988, -0.2438, 0.3505, -0.2995, 0.1381, -0.0267),
    2: (-26.097, -0.0597, 0.0465, 0.0268, -0.202, 0.3784, -0.3814, 0.2052, -0.0463),
    3: (99.0, -0.1306, 0.1983, -0.2114, 0.1341, -0.0049, -0.0843, 0.0757, -0.023),
    4: (-19.357, -0.0963, 0.1414, -0.236, 0.3578, -0.4974, 0.5023, -0.2728, 0.0568),
    5: (-1.8755, -0.0377, 0.0445, -0.2833, 0.9605, -1.7724, 1.943, -1.1128, 0.2597),
    6: (-97.267, -0.0529, 0.0313, -0.2548, 1.0857, -2.415, 3.0964, -2.1094, 0.6073),
    7: (-66.305, -0.17, -0.0426, -0.154, 0.6893, -1.226, 1.3135, -0.812, 0.2308),
    8: (19.549, -0.118, -0.0141, -0.2387, 0.7519, -1.0285, 0.7605, -0.3206, 0.0656),
    9: (31.916, -0.0788, 0.1058, -0.2912, 0.4792, -0.4459, 0.1766, -0.0286, 0.0),
    10: (-63.754, -0.1368, 0.1339, -0.1769, 0.2186, -0.1722, 0.0666, -0.0093, 0.0),
    11: (-43.951, 0.0043, -0.1404, 0.1501, -0.1184, 0.0635, -0.0201, 0.0026, 0.0),
    12: (-31.504, 0.0123, -0.0407, 0.0204, -0.005, 0.0006, -2e-05, -2e-06, 0.0),
    13: (-0.5356, -0.2928, 0.1691, -0.069, 0.0202, -0.0039, 0.0005, -3e-05, 8e-07),
    14: (-0.8282, -0.2671, 0.1453, -0.0648, 0.0205, -0.0043, 0.0006, -4e-05, 1e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7211, 0.6349, 1.544),  # 1
    (13.3234, 0.1017, None),
    (-1000.0, 0.2, 1.661),
    (4.7361, 0.1, None),
    (4.6607, 0.3335, 1.544),  # 5
    (23.5464, 0.2491, None),
    (12.1969, 0.2486, 1.544),
    (12.3859, 0.1797, None),
    (-6.4179, 0.3796, 1.651),
    (-11.3291, 0.4268, None),  # 10
    (3.3788, 0.6037, 1.544),
    (3.1853, 0.3029, None),
    (2.8749, 0.459, 1.544),
    (1.6812, 0.1384, None),
    (0.0, 0.21, None),  # 15
    (0.0, 0.5476, None),  # 16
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
