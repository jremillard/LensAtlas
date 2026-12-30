"""Miniature camera lens, 8 elements, 4.49 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0317, 0.003349, -0.018975, 0.048288, -0.071079, 0.064955, -0.037161, 0.012934, -0.0025186, 0.00021075),
    2: (-99.0, -0.022112, 0.026682, -0.013968, 0.0030379, -0.001943, 0.0028701, -0.001823, 0.00055065, -6.8511e-05),
    3: (-3.5474, -0.13148, 0.13939, -0.19207, 0.24951, -0.23558, 0.15255, -0.065103, 0.019194, -0.0034181),
    4: (-1.5904, -0.076492, 0.094342, -0.4473, 1.4755, -2.953, 3.7254, -2.8654, 1.2284, -0.22172),
    6: (-99.0, -0.010978, -0.21028, 1.006, -3.2253, 6.5228, -8.3896, 6.6807, -3.0016, 0.58249),
    7: (24.3094, 0.060813, -0.68049, 2.1648, -4.6282, 6.7594, -6.5986, 4.1286, -1.5021, 0.24259),
    8: (99.0, 0.19943, -1.3797, 3.749, -6.7991, 8.217, -6.4144, 3.0615, -0.79394, 0.082985),
    9: (98.7066, 0.29754, -1.3995, 3.2739, -5.0213, 5.0568, -3.3187, 1.3671, -0.31986, 0.032605),
    10: (99.0, 0.20467, -0.80886, 1.7449, -2.3244, 2.0071, -1.1405, 0.4161, -0.088762, 0.0084134),
    11: (0.8322, -0.0011395, -0.12859, 0.16142, -0.065531, 0.0077685, -0.015645, 0.02054, -0.0089237, 0.0013177),
    12: (98.3945, 0.039514, -0.10637, 0.10319, -0.095311, 0.063693, -0.027052, 0.0073729, -0.0014152, 0.0001662),
    13: (-7.8118, 0.060843, -0.16018, 0.19649, -0.16326, 0.082918, -0.023772, 0.0034381, -0.00016401, -6.1042e-06),
    14: (2.4988, 0.18072, -0.35537, 0.33637, -0.21392, 0.078408, -0.011963, -0.0008843, 0.00050439, -4.4587e-05),
    15: (1.2379, 0.23995, -0.2918, 0.19866, -0.096315, 0.033402, -0.0078555, 0.0011688, -9.8361e-05, 3.5503e-06),
    16: (2.0628, 0.016458, -0.060754, 0.049329, -0.019708, 0.0046188, -0.0006626, 5.7212e-05, -2.7288e-06, 5.5144e-08),
    17: (-12.5244, -0.058665, 0.015719, -0.0030401, 0.00081089, -0.00024196, 4.6047e-05, -4.9599e-06, 2.8235e-07, -6.67e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1474, 0.6957, 1.55),  # 1
    (4.8352, 0.1, None),
    (1.9672, 0.2023, 1.67),
    (1.94, 0.2111, None),
    (0.0, 0.1812, None),  # 5
    (-25.1232, 0.3604, 1.55),
    (-5.9012, 0.1, None),
    (-64.8833, 0.1976, 1.67),
    (18.8975, 0.1, None),
    (21.4299, 0.3334, 1.55),  # 10
    (-23.5723, 0.4476, None),
    (-15.8216, 0.6285, 1.67),
    (-2.0793, 0.1005, None),
    (-4.5411, 0.3141, 1.55),
    (-6.568, 0.1462, None),  # 15
    (-6.974, 0.4971, 1.67),
    (2.1123, 0.8842, None),  # 17
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[15]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
