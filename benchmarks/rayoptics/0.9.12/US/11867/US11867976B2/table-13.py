"""Miniature camera lens, 9 elements, 5.78 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.2662, 0.0001637, -0.0002965, 0.0006088, -0.0005496, 0.0002122, -1.305e-05, -1.284e-05),
    2: (0.0, -0.01735, 0.02251, -0.01426, 0.004923, -0.0007586, -4.27e-05, 1.949e-05),
    3: (-17.38, -0.02214, 0.02376, -0.01356, 0.004892, -0.0009501, 0.0001737, -1.479e-05),
    4: (-12.14, 0.02048, -0.01422, 0.01178, -0.005531, 0.001969, -0.0004031, 0.0001822),
    5: (0.0, -0.006057, -0.002176, 0.0002525, 0.0002368, 9.432e-05, 9.83e-05, -1.411e-06),
    6: (0.0, -0.003276, -0.0002231, 0.0004881, 0.000274, 0.0001281, 2.719e-05, -1.947e-05),
    7: (0.0, -0.02189, -0.0103, 8.65e-05, -0.0004172, 0.0002887, 0.0001142, -1.34e-05),
    8: (0.0, -0.007859, -0.01225, -0.001505, 0.0002254, 0.0002009, 6.641e-05, -7.056e-05),
    9: (0.0, -0.01625, -0.002674, 0.001554, 7.605e-05, 4.541e-05, 1.933e-06, -2.471e-05),
    10: (0.0, -0.04544, 0.0001287, 0.001474, 0.0004704, 4.789e-05, -4.085e-05, 3.447e-06),
    11: (0.0, -0.04179, -0.0001771, 0.002483, 1.438e-05, 0.0003191, 4.107e-05, -1.703e-05),
    12: (0.0, -0.05288, 0.01031, -0.00215, -0.001283, 0.001131, -0.0002677, 2.131e-05),
    13: (0.6353, -0.01137, 0.02138, -0.0122, 0.004164, -0.0006787, 2.955e-05, 2.363e-06),
    14: (-3.6, -0.01746, 0.01545, -0.008549, 0.002351, -0.0003049, 1.708e-05, -4.098e-07),
    15: (0.0, -0.0194, -0.0001369, -0.001221, 0.0003278, -5.499e-05, 5.501e-06, -2.57e-07),
    16: (0.0, -0.006471, -0.0008918, -0.0005327, 0.0001131, -8.039e-06, -2.867e-08, 2.386e-08),
    17: (0.0, -0.06899, 0.01525, -0.001783, 0.0001447, -8.463e-06, 3.139e-07, -5.373e-09),
    18: (-4.916, -0.0448, 0.01154, -0.002091, 0.0002371, -1.594e-05, 5.79e-07, -8.708e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.507, 0.726, 1.5443),  # 1
    (21.214, 0.056, None),
    (5.069, 0.306, 1.6707),
    (3.216, 0.259, None),
    (5.903, 0.25, 1.6707),  # 5
    (5.318, 0.353, None),
    (139.911, 0.345, 1.5443),
    (39.246, 0.038, None),
    (54.056, 0.318, 1.5443),
    (27.109, 0.251, None),  # 10
    (12.991, 0.513, 1.5443),
    (-11.396, 0.376, None),
    (-2.926, 0.25, 1.6707),
    (-2.903, 0.114, None),
    (4.149, 0.52, 1.5443),  # 15
    (7.475, 0.629, None),
    (-111.096, 0.833, 1.5443),
    (2.762, 0.25, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.539, None),  # 20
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
