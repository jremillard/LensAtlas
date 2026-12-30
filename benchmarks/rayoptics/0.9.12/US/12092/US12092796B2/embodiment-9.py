"""Miniature camera lens, 7 elements, 5.58 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0243, -0.00571, -0.00888, 0.010751, -0.00845, 0.000878, 0.00165, -0.00052, -0.00012, 4.81e-05),
    3: (-34.1369, -0.04265, 0.32297, -0.6921, 0.88812, -0.73781, 0.39795, -0.13444, 0.025797, -0.00213),
    4: (8.678, -0.09252, 0.25309, -0.36508, 0.26966, -0.00988, -0.16586, 0.13774, -0.04707, 0.006062),
    5: (-0.0207, 0.004319, 0.011691, -0.42535, 1.5155, -2.3677, 1.9872, -0.92991, 0.22788, -0.02271),
    6: (-99.0, 0.25174, -0.2138, -0.79411, 3.9625, -7.5065, 7.8196, -4.6936, 1.5274, -0.20974),
    7: (-72.3578, 0.32715, -0.37957, -0.65608, 5.6455, -13.496, 16.913, -11.962, 4.5369, -0.72289),
    8: (8.8954, 0.13389, -0.34904, 0.71399, 0.13, -2.68, 4.6188, -3.7541, 1.5351, -0.25493),
    9: (-1.9906, -0.06467, 0.076939, 0.16869, -1.1359, 3.0782, -4.8974, 4.5913, -2.3365, 0.49403),
    10: (-33.8718, -0.18038, -0.01074, -0.66267, 2.9318, -7.9175, 13.126, -13.104, 7.1857, -1.6389),
    11: (-98.999, -0.1031, -0.045, -0.06629, 0.40137, -0.8706, 1.2222, -1.0454, 0.51614, -0.11041),
    12: (0.84, 0.13915, -0.40811, 0.67083, -0.8106, 0.72269, -0.44001, 0.16569, -0.03402, 0.00289),
    13: (99.0, -0.10671, 0.38555, -0.60601, 0.46635, -0.19042, 0.033348, 0.002577, -0.00192, 0.000215),
    14: (52.3677, -0.36759, 0.8324, -1.0542, 0.7662, -0.34514, 0.10012, -0.01846, 0.001986, -9.5e-05),
    15: (63.2817, -0.30344, 0.43583, -0.46873, 0.33687, -0.16565, 0.054822, -0.01145, 0.001347, -6.8e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7283, None),  # 1
    (1.8075, 1.0122, 1.55),
    (-9.8032, 0.03, None),
    (6.0674, 0.2, 1.67),
    (2.5979, 0.167, None),  # 5
    (-11.5944, 0.2188, 1.64),
    (-10.215, 0.0383, None),
    (4.0121, 0.4293, 1.55),
    (2.4149, 0.5454, None),
    (15.9947, 0.2008, 1.61),  # 10
    (25.8099, 1.0761, None),
    (-2.6913, 0.2, 1.55),
    (274.94, 0.071, None),
    (16.0565, 0.5376, 1.67),
    (16.6435, 0.0773, None),  # 15
    (0.0, 0.12, 1.52),
    (0.0, 0.3764, None),  # 17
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
