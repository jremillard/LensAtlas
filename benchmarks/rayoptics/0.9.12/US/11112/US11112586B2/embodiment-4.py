"""Miniature camera lens, 7 elements, 4.38 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0667, -0.014558, 0.023274, -0.061141, 0.075623, -0.053156, 0.017152, 0.00032654, -0.0016367, 0.00029292),
    2: (-19.5095, -0.0082218, 0.023042, -0.069321, 0.12957, -0.17662, 0.17165, -0.10293, 0.032758, -0.0041881),
    3: (12.9951, 0.0059256, 0.048575, -0.20627, 0.45272, -0.65807, 0.62954, -0.36857, 0.11702, -0.015213),
    4: (-53.7079, -0.063104, 0.1572, -0.27835, 0.22221, 0.097125, -0.38485, 0.35781, -0.15545, 0.027557),
    5: (-1.1583, -0.14656, 0.17354, -0.29585, 0.40384, -0.25321, -0.063113, 0.19562, -0.11077, 0.021424),
    6: (0.4082, -0.059577, -0.070463, 0.52803, -2.0134, 4.7687, -6.9452, 5.9436, -2.7165, 0.50664),
    7: (79.0035, 0.024995, -0.030081, 0.1165, -0.41599, 0.86715, -0.9567, 0.39618, 0.14308, -0.12289),
    8: (68.6297, 0.0046039, -0.033296, 0.30303, -1.4674, 4.0065, -6.5573, 6.3917, -3.4163, 0.78134),
    9: (10.6044, -0.074647, -0.013597, -0.074317, 0.58609, -2.18, 4.0081, -4.0955, 2.1999, -0.48277),
    10: (84.2133, -0.096, 0.039349, -0.1876, 0.63568, -1.2983, 1.5221, -1.036, 0.38099, -0.057822),
    11: (33.1843, -0.063884, -0.052952, 0.014729, 0.16781, -0.47228, 0.57993, -0.39252, 0.14054, -0.020359),
    12: (1.6753, 0.0060857, -0.044108, 0.056735, -0.057385, 0.039769, -0.019132, 0.0061278, -0.0011371, 9.014e-05),
    13: (-0.0089, -0.080151, 0.038624, -0.0096948, 0.0020819, -0.00038271, 5.1515e-05, -4.4733e-06, 2.208e-07, -4.6875e-09),
    14: (-0.0099, -0.099744, 0.03899, -0.012197, 0.0025472, -0.00034457, 2.7763e-05, -1.1002e-06, 7.9435e-09, 4.5373e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8899, 0.7262, 1.55),  # 1
    (7.1616, 0.03, None),
    (7.543, 0.3685, 1.55),
    (8.2603, 0.03, None),
    (2.9986, 0.235, 1.67),  # 5
    (2.2027, 0.1423, None),
    (9.6738, 0.4363, 1.54),
    (-11.0649, 0.3007, None),
    (-5.5777, 0.356, 1.67),
    (-12.2439, 0.1933, None),  # 10
    (-18.443, 0.5243, 1.65),
    (-4.1099, 0.832, None),
    (-4.2182, 0.5404, 1.54),
    (3.3301, 0.2611, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.164, None),  # 16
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
