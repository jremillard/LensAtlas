"""Miniature camera lens, 7 elements, 4.42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0913, -0.012008, 0.014777, -0.050875, 0.074055, -0.065751, 0.033025, -0.0084697, 0.00076757, 2.9749e-05),
    2: (-26.4787, 0.0096136, -0.064118, 0.1632, -0.3065, 0.37109, -0.2715, 0.11857, -0.029316, 0.0032361),
    3: (15.0392, 0.027813, -0.065573, 0.12839, -0.21224, 0.22468, -0.12961, 0.036432, -0.0042101, 0.00022281),
    4: (-97.6122, -0.070242, 0.16957, -0.29585, 0.26475, -0.041851, -0.14274, 0.13933, -0.05521, 0.0086704),
    6: (-1.2291, -0.15241, 0.16854, -0.19556, 0.04866, 0.35354, -0.62811, 0.48557, -0.18472, 0.028036),
    7: (0.3557, -0.062568, -0.077873, 0.51008, -1.657, 3.2845, -4.0104, 2.8968, -1.1166, 0.17346),
    8: (74.0116, 0.024237, 0.030154, -0.25866, 0.85342, -1.7624, 2.2893, -1.8489, 0.87415, -0.18409),
    9: (76.6763, 0.0087264, -0.049951, 0.3614, -1.4128, 3.2129, -4.4758, 3.7675, -1.7573, 0.35347),
    10: (11.4302, -0.091628, 0.079467, -0.40789, 1.3408, -3.0393, 4.264, -3.6183, 1.692, -0.33401),
    11: (99.0, -0.11623, 0.085511, -0.24584, 0.57129, -0.89904, 0.8685, -0.50142, 0.15899, -0.021092),
    12: (-99.0, -0.069923, -0.0044477, -0.056552, 0.17213, -0.28143, 0.26, -0.14231, 0.042744, -0.0053082),
    13: (1.536, 0.016029, -0.038001, 0.037948, -0.028683, 0.014615, -0.0049779, 0.0011069, -0.00014462, 8.2878e-06),
    14: (-0.0216, -0.083127, 0.040771, -0.010388, 0.0021382, -0.00035187, 4.1097e-05, -3.0628e-06, 1.2852e-07, -2.2839e-09),
    15: (-0.0101, -0.10648, 0.044829, -0.015325, 0.003665, -0.00060195, 6.5218e-05, -4.3743e-06, 1.6327e-07, -2.6023e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9424, 0.6914, 1.55),  # 1
    (7.322, 0.0362, None),
    (9.0905, 0.3722, 1.55),
    (11.9565, 0.0985, None),
    (0.0, -0.0684, None),  # 5
    (3.1086, 0.235, 1.67),
    (2.2566, 0.1494, None),
    (9.943, 0.4419, 1.54),
    (-10.9819, 0.3122, None),
    (-9.4835, 0.4102, 1.67),  # 10
    (212.5785, 0.2085, None),
    (59.3021, 0.6678, 1.65),
    (-4.8636, 0.7536, None),
    (-4.199, 0.4039, 1.54),
    (3.3597, 0.2874, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.1903, None),  # 17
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
