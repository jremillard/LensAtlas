"""Microscope objective for a close object, 13 elements, 5.82 mm, magnification 3.56, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.29  # no value depends on it
DISTANCE = 1.4791  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.466, -0.00183113, 0.000220399, -4.01986e-05, 0.0),
    2: (-4.154, -0.00167302, 2.41417e-05, -9.14504e-07, 0.0),
    3: (-0.713, 6.22862e-05, 1.21873e-06, 2.05895e-08, 0.0),
    4: (-2.747, 6.5496e-05, 7.63953e-06, -3.72649e-08, 0.0),
    5: (-2888.742, -1.51322e-05, -1.13362e-07, 0.0, 0.0),
    6: (-0.115, 2.12292e-05, -4.40257e-08, 0.0, 0.0),
    7: (-2.422, -9.18841e-05, -1.6965e-06, 4.50496e-08, 0.0),
    8: (1.359, -7.73141e-05, 3.20836e-07, 1.45375e-08, 0.0),
    16: (-1.661, -3.80858e-05, 6.00548e-07, -3.31015e-09, 0.0),
    17: (0.087, -6.24513e-05, -2.33471e-07, 7.81939e-09, 0.0),
    18: (0.116, 6.47632e-06, 1.93794e-06, 8.7543e-08, 0.0),
    19: (-2.967, 3.57609e-05, -1.49735e-06, 2.83588e-08, 0.0),
    20: (-0.611, -1.58294e-05, -1.07032e-06, -9.97644e-08, 0.0),
    21: (-1.189, 0.00012867, -1.99874e-06, -1.23533e-08, 0.0),
    22: (-30.969, 0.000214284, -2.50014e-06, -3.94482e-08, 1.75181e-11),
    23: (0.274, -0.000140593, -2.34596e-07, -2.72736e-09, -1.34264e-10),
    24: (-4.46, -0.000831533, 6.06058e-06, 7.30319e-08, -5.38583e-10),
    25: (-1.87, -0.000781641, 2.80809e-05, -5.72873e-07, 6.4307e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.744, 4.55, 1.53368),  # 1
    (-28.324, 0.05, None),
    (17.647, 4.11, 1.6349),
    (-10.252, 0.05, None),
    (368.125, 0.7, 1.58364),  # 5
    (23.485, 0.05, None),
    (7.303, 3.75, 1.497),
    (-16.608, 0.05, None),
    (27.992, 3.48, 1.618),
    (-7.24, 0.5, 1.72047),  # 10
    (11.712, 0.93, None),
    (0.0, 0.68, None),
    (-16.247, 0.5, 1.72047),
    (14.941, 2.48, 1.618),
    (-17.172, 0.05, None),  # 15
    (10.25, 5.04, 1.497),
    (-14.686, 7.09, None),
    (-7.433, 3.4, 1.58364),
    (-10.047, 2.59, None),
    (-6.674, 5.39, 1.61421),  # 20
    (-5.707, 2.1, None),
    (-11.71, 2.68, 1.6349),
    (-20.113, 0.08, None),
    (5.56, 4.27, 1.53368),
    (2.881, 4.5, None),  # 25
    (0.0, 0.3, 1.5164),
    (0.0, 2.87, None),  # 27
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
radius, thickness, index = ROWS[9]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[21]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
print(json.dumps(out))
