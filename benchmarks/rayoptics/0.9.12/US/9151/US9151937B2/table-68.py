"""Microscope objective for a close object, 17 elements, 7.51 mm, magnification 3.51, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.38  # no value depends on it
DISTANCE = 1.758  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (4.443, -0.000105776, -3.64425e-07, 1.98904e-09),
    2: (-19.238, -3.91023e-05, -3.11804e-08, -5.67242e-11),
    3: (-20.954, 2.62599e-06, 1.82851e-08, 4.54659e-11),
    4: (9.94, -1.619e-05, 9.03155e-09, 1.79996e-10),
    5: (1.123, 2.67856e-07, -3.15865e-08, 3.49785e-11),
    6: (-2.027, 3.50357e-06, 2.04747e-08, 6.93297e-11),
    7: (2.496, -4.68859e-06, -7.75345e-09, 6.0239e-11),
    8: (3.339, 3.50988e-07, 2.15482e-08, -2.56013e-11),
    9: (3.604, 1.20384e-07, 1.78755e-08, -3.15317e-13),
    10: (0.355, 1.247e-05, 2.89708e-10, 3.47525e-11),
    11: (1.839, 3.37433e-06, 3.63821e-09, 5.61429e-11),
    12: (-10.495, -1.54011e-05, -1.4907e-09, 3.23097e-11),
    17: (0.528, -5.62809e-07, -5.77511e-09, -1.61623e-11),
    18: (-142.321, 4.44624e-06, 9.0678e-09, -3.0076e-11),
    23: (-1.909, -9.55582e-07, -2.84663e-09, 4.48649e-12),
    24: (-158.29, -2.56151e-06, -1.96788e-09, 4.34014e-12),
    25: (-1.408, -7.29707e-06, -3.93011e-09, -1.35076e-11),
    26: (-36.249, 6.21711e-07, -2.35958e-09, -9.9177e-12),
    27: (-11.909, -5.75821e-06, 3.19672e-08, -4.31284e-11),
    28: (-1.033, -2.20475e-05, 7.79789e-08, 9.56535e-11),
    29: (5.439, -2.60359e-05, 9.13286e-08, 2.72747e-12),
    30: (2.91, -1.84445e-06, 5.39362e-08, -9.4228e-11),
    31: (-0.869, 3.3346e-05, -1.85661e-08, 8.80359e-11),
    32: (-24.51, -1.19291e-05, -5.06023e-10, -1.47595e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-63.538, 10.02, 1.85135),  # 1
    (32.204, 0.05, None),
    (32.533, 7.0, 1.53368),
    (-106.297, 0.26, None),
    (54.3, 10.0, 1.497),  # 5
    (-23.738, 0.98, None),
    (85.904, 4.2, 1.497),
    (-97.52, 0.06, None),
    (105.081, 8.88, 1.6349),
    (-33.023, 0.42, None),  # 10
    (-38.264, 2.8, 1.58364),
    (53.734, 0.07, None),
    (62.691, 11.68, 1.497),
    (-22.596, 5.75, 1.72047),
    (-112.813, 3.53, None),  # 15
    (0.0, -1.56, None),
    (70.148, 2.54, 1.53368),
    (-183.515, 0.24, None),
    (-284.51, 8.92, 1.497),
    (-28.52, 8.41, 1.72047),  # 20
    (198.897, 17.49, 1.497),
    (-40.316, 16.34, None),
    (93.66, 5.46, 1.84666),
    (212.953, 16.44, None),
    (25.378, 9.46, 1.53368),  # 25
    (-119.565, 0.48, None),
    (52.177, 9.92, 1.53368),
    (10.383, 12.85, None),
    (-44.349, 7.33, 1.53368),
    (-53.218, 2.07, None),  # 30
    (-20.191, 10.09, 1.53368),
    (50.82, 2.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 1.8, None),  # 34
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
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
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[16]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
radius, thickness, index = ROWS[18]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)], first=19))
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[20]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
radius, thickness, index = ROWS[22]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)], first=23))
radius, thickness, index = ROWS[24]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[25][0], 0.0, None)], first=25))
radius, thickness, index = ROWS[26]
out["f_element15"] = focal_length(build([(radius, thickness, index), (ROWS[27][0], 0.0, None)], first=27))
radius, thickness, index = ROWS[28]
out["f_element16"] = focal_length(build([(radius, thickness, index), (ROWS[29][0], 0.0, None)], first=29))
radius, thickness, index = ROWS[30]
out["f_element17"] = focal_length(build([(radius, thickness, index), (ROWS[31][0], 0.0, None)], first=31))
print(json.dumps(out))
