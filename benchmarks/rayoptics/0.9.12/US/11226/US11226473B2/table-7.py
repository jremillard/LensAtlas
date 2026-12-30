"""Miniature camera lens, 8 elements, 5.86 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.08543, -0.00896, -0.01088, 0.01038, -0.00321, -0.00018, 0.00036, -9.51e-05, 1.08e-05, -4.76e-07),
    2: (-2.8028, 0.02702, -0.08985, 0.09881, -0.05398, 0.01674, -0.0031, 0.00034, -2.04e-05, 5.17e-07),
    3: (-0.07196, 0.03331, -0.09038, 0.10145, -0.06185, 0.02254, -0.00506, 0.00068, -5.13e-05, 0.0),
    4: (-51.46079, -0.00605, -0.01711, 0.04512, -0.0696, 0.06467, -0.03586, 0.01157, -0.00197, 0.00014),
    5: (-0.14708, -0.00493, -0.00154, 0.01744, -0.03721, 0.04178, -0.02795, 0.01078, -0.00217, 0.000175),
    6: (-5.29575, -0.03019, 0.03685, 0.04338, -0.17617, 0.21221, -0.13701, 0.05081, -0.01016, 0.00085),
    7: (43.785, -0.04948, 0.04692, 0.03739, -0.17361, 0.2253, -0.15814, 0.06435, -0.01423, 0.00132),
    8: (-7.18081, 0.01191, -0.06665, 0.23648, -0.43457, 0.49426, -0.35382, 0.15502, -0.03792, 0.00396),
    9: (9e-05, -0.00608, -0.00747, -0.01422, 0.04541, -0.05406, 0.03548, -0.01327, 0.00263, -0.00022),
    10: (-0.0001, -0.00471, -0.01658, 0.00898, 0.00223, -0.00511, 0.00282, -0.00077, 0.000104, -5.6e-06),
    11: (-1e-05, 0.0202, -0.03844, 0.01826, -0.00496, 0.0007, -2e-05, -1e-05, 2.06e-06, -1.07e-07),
    12: (-36.08705, 0.06225, -0.05331, 0.02002, -0.00438, 0.0006, -5e-05, 3.04e-06, -9.95e-08, 1.43e-09),
    13: (-1.18e-05, 0.03201, -0.02025, 0.00325, 0.00047, -0.00025, 3.82e-05, -2.98e-06, 1.19e-07, -1.91e-09),
    14: (-0.0003, 0.01654, -0.00698, 0.0021, -0.00044, 6.09e-05, -5.29e-06, 2.76e-07, -7.88e-09, 9.44e-11),
    15: (-13.89436, -0.09337, 0.02877, -0.00686, 0.00121, -0.000131, 8.17e-06, -2.73e-07, 4.61e-09, -4.89e-11),
    16: (-6.56558, -0.03603, 0.0104, -0.00223, 0.00031, -2.83e-05, 1.64e-06, -5.82e-08, 1.13e-09, -9.02e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.75991, 0.26044, 1.5441),  # 1
    (4.76163, 0.02484, None),
    (3.19783, 0.63258, 1.5441),
    (25.99389, 0.24946, None),
    (6.18054, 0.5746, 1.5441),  # 5
    (-15.39273, 0.02484, None),
    (10.68026, 0.25425, 1.65739),
    (3.58622, 0.44592, None),
    (-24.07628, 0.59387, 1.68902),
    (-21.33535, 0.51446, None),  # 10
    (5.20519, 0.5464, 1.5441),
    (7.09146, 0.32327, None),
    (72.67215, 0.83559, 1.5441),
    (-6.40939, 0.3946, None),
    (12.76799, 0.71139, 1.5366),  # 15
    (2.02247, 0.31044, None),
    (0.0, 0.11, None),
    (0.0, 0.62, None),  # 18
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
