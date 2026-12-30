"""Miniature camera lens, 8 elements, 3.98 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.6282, -0.00577, 0.018525, -0.12114, 0.38872, -0.70243, 0.75839, -0.48662, 0.17199, -0.02601),
    2: (10.1425, -0.02211, -0.0169, 0.063017, -0.16789, 0.26751, -0.22657, 0.082921, 0.004636, -0.0084),
    3: (-9.1158, -0.01259, -0.0625, -0.01075, 0.34692, -0.88489, 1.2061, -0.94637, 0.40377, -0.07281),
    4: (-99.0, -0.07589, -0.1552, 0.38692, -0.44977, 0.26066, -0.02614, -0.05489, 0.028148, -0.00405),
    5: (0.2435, -0.14528, -0.20551, 0.42102, -0.61442, 0.77477, -0.80406, 0.56397, -0.22218, 0.036627),
    6: (-0.1365, -0.06517, -0.17035, 0.28199, -0.27565, 0.19291, -0.11773, 0.060998, -0.01974, 0.002701),
    7: (-27.8269, 0.017562, -0.03136, 0.073184, -0.14572, 0.19988, -0.17755, 0.092209, -0.02505, 0.002737),
    8: (0.0282, 0.003143, 0.042048, -0.06898, 0.071829, -0.04391, 0.019258, -0.00781, 0.002444, -0.00035),
    9: (-10.873, -0.04367, 0.073558, -0.10726, 0.10404, -0.05897, 0.018155, -0.00213, -0.00024, 6.21e-05),
    10: (-31.431, -0.12577, 0.11972, -0.10061, 0.045032, 0.005522, -0.0184, 0.009722, -0.00231, 0.000214),
    11: (1.0733, -0.13778, 0.019029, -0.00641, 0.008747, -0.00648, 0.002341, -0.00078, 0.000238, -3e-05),
    12: (0.0136, -0.11255, -0.01071, 0.028068, -0.01296, 0.000854, 0.001346, -0.00057, 9.98e-05, -6.8e-06),
    13: (80.0, -0.00898, 0.025376, -0.04788, 0.038066, -0.02153, 0.008047, -0.00175, 0.000188, -6.9e-06),
    14: (69.435, -0.02564, 0.032591, -0.02108, 0.008513, -0.00211, 0.000299, -2.2e-05, 6.22e-07, 1.96e-09),
    15: (2.8831, -0.08363, 0.034588, 0.008193, -0.00754, 0.001965, -0.00027, 2.08e-05, -8.7e-07, 1.56e-08),
    16: (-6.2642, -0.0449, 0.011305, -0.00075, -0.00021, 3.85e-05, 3.75e-07, -6.1e-07, 5.61e-08, -1.7e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.4043, 0.4904, 1.59),  # 1
    (4.8332, 0.2337, None),
    (30.3861, 0.2, 1.49),
    (-102.492, 0.1, None),
    (3.3094, 0.2558, 1.76),  # 5
    (2.8018, 0.3418, None),
    (-8.3271, 0.7178, 1.62),
    (-1.8189, 0.1106, None),
    (-4.6256, 0.4564, 1.69),
    (-3.7712, 0.1047, None),  # 10
    (3.5243, 0.262, 1.7),
    (2.1689, 0.771, None),
    (-40.413, 0.3959, 1.55),
    (100.0, 0.3152, None),
    (-6.5139, 0.468, 1.65),  # 15
    (4.5985, 0.1, None),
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
