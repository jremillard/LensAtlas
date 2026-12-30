"""Miniature camera lens, 7 elements, 3.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0179, -0.02299, 0.096412, -0.2985, 0.54329, -0.62498, 0.44874, -0.19448, 0.045436, -0.00432),
    2: (-7.9777, -0.0449, -0.01409, 0.081942, -0.17777, 0.23282, -0.19819, 0.10449, -0.03079, 0.003868),
    3: (-28.3104, -0.1163, 0.098568, -0.15952, 0.60029, -1.1718, 1.2694, -0.77053, 0.24, -0.02772),
    4: (-7.3895, -0.07063, -0.03781, 0.66015, -2.6832, 7.4011, -13.205, 14.426, -8.7536, 2.2675),
    5: (59.7351, -0.05221, 0.017792, -0.43394, 1.3392, -2.4129, 2.2781, -0.67545, -0.50271, 0.34176),
    6: (-98.8063, -0.11854, 0.15745, -0.75891, 1.5284, -1.9096, 1.3801, -0.33095, -0.18477, 0.096125),
    7: (89.8404, -0.24843, 0.47234, -1.4941, 2.8342, -3.4064, 2.5451, -1.0222, 0.12813, 0.017206),
    8: (33.5544, -0.18674, 0.23413, -0.32258, 0.057694, 0.44253, -0.6675, 0.4372, -0.14424, 0.020347),
    9: (99.0, -0.14461, 0.21, -0.49195, 1.2525, -2.5242, 3.1256, -2.2424, 0.85625, -0.13428),
    10: (-99.0, -0.14717, -0.0004, 0.1684, -0.2791, 0.19195, -0.04617, -0.00361, 0.002385, -0.0001),
    11: (28.5352, -0.00965, -0.18147, 0.20645, -0.00144, -0.31467, 0.37506, -0.2077, 0.058326, -0.00666),
    12: (-10.1241, 0.024436, -0.12564, 0.22571, -0.20861, 0.10152, -0.02513, 0.002399, 0.000122, -2.9e-05),
    13: (-1.4066, -0.28427, 0.26953, -0.20218, 0.13204, -0.05767, 0.015471, -0.00246, 0.000215, -7.9e-06),
    14: (-14.5668, -0.16803, 0.15103, -0.10319, 0.049357, -0.01624, 0.003545, -0.00049, 3.75e-05, -1.2e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6526, 0.7744, 1.55),  # 1
    (4.9179, 0.1627, None),
    (6.0435, 0.23, 1.67),
    (3.7495, 0.1965, None),
    (8.7775, 0.4612, 1.55),  # 5
    (-23.7448, 0.07, None),
    (17.7789, 0.2588, 1.67),
    (7.4627, 0.1456, None),
    (201.7599, 0.2788, 1.67),
    (-497.17, 0.2044, None),  # 10
    (8.5562, 0.4943, 1.55),
    (-1.7358, 0.2558, None),
    (-3.1243, 0.3115, 1.54),
    (1.6285, 0.305, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.5578, None),  # 16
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
