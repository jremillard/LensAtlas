"""Miniature camera lens, 8 elements, 3.92 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.6551, -0.00495, 0.017564, -0.12034, 0.3891, -0.70237, 0.75837, -0.48662, 0.17199, -0.02601),
    2: (10.1329, -0.01782, -0.02957, 0.072285, -0.1262, 0.12557, -0.03157, -0.0512, 0.047656, -0.01277),
    3: (80.0, 0.008753, -0.10824, 0.093599, 0.13512, -0.54678, 0.81023, -0.63834, 0.26366, -0.04498),
    4: (-61.9558, -0.07969, -0.15534, 0.38747, -0.44954, 0.26063, -0.02628, -0.05489, 0.028148, -0.00405),
    5: (-0.3524, -0.15203, -0.15977, 0.27912, -0.4178, 0.62152, -0.73017, 0.53282, -0.20568, 0.031697),
    6: (-0.0916, -0.06198, -0.14732, 0.19383, -0.15633, 0.12085, -0.11265, 0.079491, -0.02946, 0.004265),
    7: (-22.3245, 0.011398, -0.01597, 0.049576, -0.12036, 0.181, -0.16648, 0.086905, -0.0234, 0.002519),
    8: (0.0309, 0.003429, 0.04092, -0.06879, 0.071239, -0.04105, 0.015827, -0.00597, 0.001954, -0.00029),
    9: (-10.4694, -0.03478, 0.045498, -0.06107, 0.047815, -0.00981, -0.01026, 0.008012, -0.00225, 0.000231),
    10: (-31.9893, -0.12577, 0.11158, -0.07711, 0.01067, 0.033964, -0.03209, 0.013481, -0.00285, 0.000244),
    11: (0.6334, -0.15049, 0.038022, -0.02767, 0.020413, -0.00916, 0.002078, -0.00052, 0.000198, -2.9e-05),
    12: (0.0056, -0.10323, -0.01315, 0.022723, -0.00502, -0.00452, 0.003404, -0.00102, 0.000153, -9.4e-06),
    13: (73.9945, 0.011542, 0.007444, -0.02745, 0.01533, -0.00495, 0.001212, -0.00023, 2.48e-05, -9.9e-07),
    14: (80.0, -0.00032, 0.020133, -0.02438, 0.013742, -0.00426, 0.000761, -7.8e-05, 4.31e-06, -9.9e-08),
    15: (2.934, -0.08229, 0.034416, 0.008166, -0.00754, 0.001965, -0.00027, 2.08e-05, -8.7e-07, 1.56e-08),
    16: (-8.3495, -0.05388, 0.015665, -0.00112, -0.00055, 0.000174, -2.4e-05, 1.83e-06, -7.3e-08, 1.18e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3758, 0.4493, 1.59),  # 1
    (5.0899, 0.2138, None),
    (-78.2723, 0.2, 1.49),
    (29.0105, 0.1, None),
    (2.78, 0.2668, 1.76),  # 5
    (2.766, 0.3723, None),
    (-10.1246, 0.7461, 1.62),
    (-1.8173, 0.105, None),
    (-4.5937, 0.5972, 1.69),
    (-3.8594, 0.1025, None),  # 10
    (3.4582, 0.2204, 1.7),
    (2.1606, 0.7365, None),
    (-28.7691, 0.3744, 1.55),
    (65.0698, 0.307, None),
    (-7.3478, 0.3, 1.65),  # 15
    (4.266, 0.1566, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.0811, None),  # 18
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
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
