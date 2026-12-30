"""Wide-angle lens, 7 elements, 2.14 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-38.8639, 0.37566, -0.51259, 0.51041, -0.3485, 0.15123, -0.037711, 0.0040573, 0.0, 0.0),
    2: (12.316, 0.94719, -1.3917, 1.7358, -1.4289, 1.2785, -1.8386, 1.0055, 0.0, 0.0),
    3: (1.7585, 0.1456, -0.54633, 1.5843, -3.4965, 5.2278, -5.7144, 3.1538, 0.0, 0.0),
    4: (5.324, 0.14656, 0.092541, -0.76464, 7.7389, -25.555, 32.896, 8.7561, 0.0, 0.0),
    5: (6.2493, 0.090616, -0.81723, 10.218, -83.966, 423.79, -1337.7, 2550.1, -2672.3, 1184.6),
    6: (4.9811, -0.81806, 5.5946, -40.001, 170.54, -464.22, 820.03, -895.85, 532.68, -121.26),
    7: (99.0, -1.1778, 7.4186, -51.107, 223.62, -662.85, 1340.6, -1744.2, 1307.4, -428.76),
    8: (-22.7848, -0.69389, 3.7817, -16.982, 50.399, -98.473, 125.6, -99.56, 44.268, -8.4374),
    9: (36.7826, -0.29189, 2.4282, -13.293, 46.351, -103.64, 148.34, -131.43, 65.678, -14.167),
    10: (-14.1355, 0.13651, -0.35052, 0.42908, -0.50862, 1.9127, -5.3435, 7.476, -5.1066, 1.3705),
    11: (19.4261, -0.078864, 0.20249, -0.37816, 1.0065, -1.6307, 0.50673, 1.7209, -2.0177, 0.66549),
    12: (-0.2655, -0.12145, 0.45992, -0.89019, 1.5335, -1.4748, 0.61611, 0.11058, -0.20339, 0.055047),
    13: (-99.0, -0.34034, 0.43918, -0.71412, 0.95117, -0.97617, 0.70903, -0.34707, 0.10269, -0.013457),
    14: (-3.011, -0.14409, 0.11205, -0.066659, 0.028179, -0.0081665, 0.0015647, -0.00018814, 1.2802e-05, -3.7555e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.3263, 0.287, 1.54),  # 1
    (5.6295, 0.2448, None),
    (1.6155, 0.4026, 1.64),
    (2.9594, 0.2118, None),
    (3.3632, 0.548, 1.55),  # 5
    (-2.4098, 0.024, None),
    (-30.1459, 0.24, 1.67),
    (3.7137, 0.024, None),
    (12.7928, 0.3253, 1.55),
    (-5.4871, 0.0243, None),  # 10
    (-8.6444, 0.612, 1.55),
    (-1.2361, 0.3515, None),
    (-100.0, 0.9903, 1.54),
    (1.5006, 0.3422, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.2772, None),  # 16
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
