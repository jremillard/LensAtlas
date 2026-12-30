"""Microscope objective for a close object, 13 elements, 6.16 mm, magnification 3.56, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.31  # no value depends on it
DISTANCE = 1.1252  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.659, -0.00204816, 0.00023532, -4.8152e-05, 0.0),
    2: (-1.065, -0.00168684, 2.29728e-05, -9.2518e-07, 0.0),
    3: (-0.588, 6.51788e-05, 1.13163e-06, 1.95724e-08, 0.0),
    4: (-2.72, 6.41977e-05, 7.66373e-06, -3.8682e-08, 0.0),
    5: (-1871.246, -1.46877e-05, -2.79488e-07, 0.0, 0.0),
    6: (-0.064, 2.14004e-05, 4.39293e-08, 0.0, 0.0),
    7: (-2.423, -9.35989e-05, -1.7393e-06, 5.12031e-08, 0.0),
    8: (1.436, -7.63094e-05, 4.05361e-07, 1.19948e-08, 0.0),
    16: (-1.67, -3.89307e-05, 5.41575e-07, -3.89066e-09, 0.0),
    17: (0.072, -6.09183e-05, -2.19847e-07, 6.07739e-09, 0.0),
    18: (0.089, 9.88125e-06, 2.25429e-06, 5.40413e-08, 0.0),
    19: (-2.92, 2.34541e-05, -1.7073e-06, 1.38533e-08, 0.0),
    20: (-0.618, -1.37263e-05, -1.25116e-06, -8.15675e-08, 0.0),
    21: (-1.185, 0.000129062, -1.87858e-06, -1.27341e-08, 0.0),
    22: (-30.535, 0.000212596, -2.32471e-06, -3.18933e-08, 2.4926e-11),
    23: (0.06, -0.00013402, -1.7646e-07, 8.5127e-10, -1.31091e-10),
    24: (-4.296, -0.000813846, 6.17276e-06, 7.50056e-08, -7.0135e-10),
    25: (-1.86, -0.000820694, 2.77718e-05, -5.24812e-07, 5.58526e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.269, 4.8, 1.53368),  # 1
    (-27.398, 0.05, None),
    (17.424, 4.12, 1.6349),
    (-10.162, 0.05, None),
    (329.227, 0.61, 1.58364),  # 5
    (23.639, 0.05, None),
    (7.301, 4.38, 1.497),
    (-16.656, 0.05, None),
    (26.802, 3.49, 1.618),
    (-7.076, 0.5, 1.72047),  # 10
    (11.663, 1.25, None),
    (0.0, 0.71, None),
    (-16.523, 0.5, 1.72047),
    (14.445, 2.57, 1.618),
    (-18.236, 0.06, None),  # 15
    (10.173, 4.62, 1.497),
    (-14.804, 6.97, None),
    (-7.554, 4.14, 1.58364),
    (-9.958, 2.28, None),
    (-7.176, 4.95, 1.61421),  # 20
    (-5.83, 2.02, None),
    (-11.735, 2.84, 1.6349),
    (-20.945, 0.05, None),
    (5.546, 4.33, 1.53368),
    (2.897, 4.5, None),  # 25
    (0.0, 0.3, 1.5164),
    (0.0, 3.63, None),  # 27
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
