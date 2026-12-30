"""Miniature camera lens, 8 elements, 4.07 mm, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-178.5029, 0.012972, -0.026497, -0.060451, 0.23476, -0.32664, 0.25032, -0.11151, 0.027085, -0.0027763),
    2: (93.9283, 0.073501, -0.29354, 0.51065, -0.46812, 0.19704, 0.025036, -0.066396, 0.02752, -0.0039291),
    3: (-15.4408, 0.25372, -0.61523, 1.0006, -1.0871, 0.73711, -0.30728, 0.076628, -0.010495, 0.00060773),
    4: (-16.3113, 0.079193, -0.34104, 0.36969, -0.29686, 0.24928, -0.15639, 0.057562, -0.011041, 0.00085561),
    5: (-16.9256, 0.025356, -0.17132, 0.14746, -0.18032, 0.37209, -0.36509, 0.17063, -0.037903, 0.0032041),
    6: (78.0213, -0.11565, 0.20086, -0.3797, 0.50151, -0.41305, 0.2053, -0.059591, 0.0092918, -0.00060176),
    7: (40.8274, -0.10359, 0.17685, -0.27961, 0.23013, 0.00029488, -0.18871, 0.17745, -0.070671, 0.010647),
    8: (-17.401, 0.049278, -0.014961, -0.012326, 0.039778, -0.096895, 0.1601, -0.1357, 0.05693, -0.0093069),
    9: (-94.4315, -0.060144, 0.090133, -0.22371, 0.39423, -0.43935, 0.29848, -0.11802, 0.02479, -0.0021335),
    10: (-0.7097, -0.10172, 0.085335, -0.158, 0.17715, -0.10482, 0.022535, 0.0071167, -0.004397, 0.00059749),
    11: (-37.3823, -0.017438, 0.11562, -0.25074, 0.25363, -0.17508, 0.085041, -0.028236, 0.0056763, -0.00050337),
    12: (99.0, -0.0089633, 0.067182, -0.12894, 0.089728, -0.035408, 0.0088093, -0.0013722, 0.00012171, -4.6565e-06),
    13: (-28.1256, 0.16616, -0.29294, 0.26772, -0.21156, 0.11662, -0.040166, 0.0082981, -0.00094561, 4.582e-05),
    14: (-49.0033, 0.11786, -0.14144, 0.054122, -0.0093723, 0.0001911, 0.00025544, -5.3462e-05, 4.7219e-06, -1.6119e-07),
    15: (-6.5271, -0.1874, 0.042442, 0.0045537, -0.0029083, 0.00027272, 4.2136e-05, -1.1167e-05, 9.002e-07, -2.5741e-08),
    16: (-3.8796, -0.14171, 0.064567, -0.020532, 0.004846, -0.00083611, 9.9359e-05, -7.5022e-06, 3.1775e-07, -5.674e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.4755, 0.25, 1.64),  # 1
    (67.2497, 0.0544, None),
    (1.9983, 0.3513, 1.55),
    (1.9509, 0.0897, None),
    (2.2976, 0.5268, 1.55),  # 5
    (-12.8346, 0.0435, None),
    (8.5724, 0.3168, 1.67),
    (3.1851, 0.4636, None),
    (9.6917, 0.3725, 1.65),
    (8.4127, 0.2894, None),  # 10
    (5.5156, 0.408, 1.55),
    (799.6898, 0.1862, None),
    (9.269, 0.408, 1.65),
    (8.3201, 0.1, None),
    (1.4129, 0.4717, 1.55),  # 15
    (1.0158, 0.2809, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6756, None),  # 18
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
