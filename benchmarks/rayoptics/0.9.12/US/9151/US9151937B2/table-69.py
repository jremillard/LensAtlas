"""Microscope objective for a close object, 17 elements, 3.49 mm, magnification 3.51, NA 0.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.17  # no value depends on it
DISTANCE = 1.4246  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.844, -0.000595233, -2.01185e-05, -4.04057e-08, 0.0),
    2: (-26.594, -0.000291563, 3.38545e-08, -4.48601e-09, 0.0),
    3: (-38.988, 1.31076e-05, 1.39853e-07, 7.03094e-09, 0.0),
    4: (7.191, -8.19846e-05, -3.0682e-07, 2.4734e-08, 0.0),
    5: (1.384, 5.08576e-06, -7.77373e-07, 6.23909e-09, 0.0),
    6: (-1.761, 1.48354e-05, 4.8692e-07, 6.06003e-09, 0.0),
    7: (-14.126, -5.35357e-05, -2.2501e-07, 6.88366e-09, 0.0),
    8: (-2.133, 1.05864e-05, 6.95122e-07, -3.15146e-09, 0.0),
    9: (3.451, 2.22795e-06, 4.87778e-07, -1.66619e-09, 0.0),
    10: (0.36, 0.000103539, -6.33943e-08, 4.04592e-09, 0.0),
    11: (1.941, 2.37787e-05, 1.62382e-07, 7.66827e-09, 0.0),
    12: (-10.761, -0.00013099, -1.71078e-07, 5.02262e-09, 0.0),
    17: (-0.267, -1.00551e-05, -2.52136e-07, 4.24466e-10, 0.0),
    18: (-207.405, 2.84376e-05, 3.79772e-07, -4.21658e-09, 0.0),
    23: (-1.706, -7.10617e-06, -8.60971e-08, 7.01716e-10, 0.0),
    24: (-186.451, -2.28317e-05, -6.42653e-08, 6.74174e-10, 0.0),
    25: (-1.569, -6.55071e-05, -2.05782e-07, -4.37955e-09, -2.52773e-14),
    26: (-3.839, -8.01566e-06, -2.54791e-07, -1.15935e-09, -2.54003e-14),
    27: (-34.425, -4.77157e-05, 1.08255e-06, -4.06557e-09, 0.0),
    28: (-1.002, -0.000154742, 2.47821e-06, -3.91574e-09, 0.0),
    29: (-50.008, -5.21414e-05, 4.83615e-07, -8.84765e-09, 1.50137e-12),
    30: (-29.019, 0.000122863, 8.9077e-07, -5.28257e-09, 5.46743e-13),
    31: (-0.773, 0.000316385, 9.7444e-08, 1.40543e-08, -5.53413e-14),
    32: (-16.868, -0.000176589, 8.02882e-07, -7.40507e-09, -1.70931e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-29.955, 5.67, 1.85135),  # 1
    (21.219, 0.05, None),
    (26.565, 3.07, 1.53368),
    (-29.352, 0.05, None),
    (27.194, 4.58, 1.497),  # 5
    (-12.447, 0.05, None),
    (41.662, 1.69, 1.497),
    (-59.59, 0.05, None),
    (44.366, 3.67, 1.6349),
    (-17.202, 0.5, None),  # 10
    (-19.67, 1.21, 1.58364),
    (30.021, 0.2, None),
    (23.366, 5.25, 1.497),
    (-12.616, 0.5, 1.72047),
    (68.194, 2.31, None),  # 15
    (0.0, -1.1, None),
    (21.245, 1.85, 1.53368),
    (-93.246, 0.09, None),
    (-148.608, 2.9, 1.497),
    (-12.601, 1.24, 1.72047),  # 20
    (37.919, 4.85, 1.497),
    (-24.743, 6.71, None),
    (34.68, 2.1, 1.84666),
    (92.807, 9.47, None),
    (12.166, 7.28, 1.53368),  # 25
    (-40.917, 0.63, None),
    (40.697, 4.65, 1.53368),
    (5.464, 4.96, None),
    (69.863, 4.34, 1.53368),
    (-23.297, 2.44, None),  # 30
    (-8.406, 3.04, 1.53368),
    (13.145, 2.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 0.95, None),  # 34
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
