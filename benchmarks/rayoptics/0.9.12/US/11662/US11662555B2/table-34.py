"""Miniature camera lens, 8 elements, 4.45 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1207, -0.004193, 0.025567, -0.07572, 0.1261, -0.12937, 0.0816, -0.03089, 0.006343, -0.00054),
    2: (-99.0, 0.034855, -0.14622, 0.30283, -0.39921, 0.34262, -0.19153, 0.066938, -0.01323, 0.001127),
    3: (-85.2855, 0.030922, -0.2046, 0.45796, -0.64463, 0.63514, -0.43135, 0.19186, -0.04991, 0.005714),
    4: (3.1466, -0.048383, -0.08366, 0.20808, -0.23472, 0.047685, 0.24421, -0.32894, 0.17808, -0.03654),
    5: (95.7339, -0.029159, 0.012919, -0.28218, 0.92141, -1.731, 2.0289, -1.4509, 0.57795, -0.09862),
    6: (21.7334, 0.0045809, -0.15079, -0.13195, 0.83708, -1.2613, 0.98012, -0.42707, 0.098445, -0.00931),
    7: (48.8368, -0.0033543, -0.10488, -0.15515, 0.75875, -1.1211, 0.87322, -0.3814, 0.089144, -0.00862),
    8: (99.0, -0.05656, -0.01789, 0.15048, -0.33944, 0.26899, -0.03293, -0.0646, 0.033842, -0.00498),
    9: (16.6842, -0.017508, -0.20664, 0.35015, -0.08945, -0.6663, 1.152, -0.84856, 0.30129, -0.04213),
    10: (79.1302, 0.092688, -0.47676, 0.94968, -1.2712, 1.1216, -0.61369, 0.195, -0.03232, 0.00218),
    11: (15.1429, 0.10248, -0.29727, 0.4456, -0.48814, 0.34041, -0.14254, 0.032314, -0.00312, 0.0),
    12: (-11.4177, -0.0010254, -0.0719, 0.1445, -0.17527, 0.11614, -0.0432, 0.008437, -0.00067, 0.0),
    13: (-64.3335, -0.013278, -0.07548, 0.060683, -0.01719, -0.01362, 0.012394, -0.00371, 0.000397, 0.0),
    14: (-99.0, 0.033037, -0.08126, 0.059231, -0.02709, 0.00762, -0.00127, 0.000114, -4.2e-06, 0.0),
    15: (-16.8811, -0.16496, 0.034244, 0.00841, -0.00625, 0.001584, -0.00021, 1.49e-05, -4.3e-07, 0.0),
    16: (-0.7776, -0.21155, 0.09323, -0.03385, 0.008895, -0.00154, 0.000164, -9.7e-06, 2.43e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.082, 0.8194, 1.55),  # 1
    (60.9272, 0.0493, None),
    (6.8227, 0.23, 1.65),
    (2.8807, 0.3325, None),
    (12.2111, 0.4804, 1.55),  # 5
    (-6.9663, 0.025, None),
    (-9.6014, 0.2, 1.55),
    (-38.6558, 0.1449, None),
    (-14.0, 0.2046, 1.66),
    (-13.0, 0.1531, None),  # 10
    (8.2009, 0.3995, 1.55),
    (10.7418, 0.3097, None),
    (5.9043, 0.8018, 1.65),
    (7.874, 0.3123, None),
    (5.951, 0.4035, 1.54),  # 15
    (1.8081, 0.3243, None),
    (0.0, 0.1213, 1.52),
    (0.0, 0.3003, None),  # 18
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
