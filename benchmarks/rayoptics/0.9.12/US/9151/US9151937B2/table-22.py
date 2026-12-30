"""Microscope objective for a close object, 13 elements, 9.09 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.45  # no value depends on it
DISTANCE = 30.001  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 4.20748e-06, 0.0),
    2: (0.0, 1.02174e-05, 0.0),
    5: (0.362, -1.39316e-06, 0.0),
    8: (0.0, 7.34221e-05, 0.0),
    16: (-0.579, -0.000111345, 0.0),
    17: (0.0, -0.00039726, 0.0),
    18: (0.0, 0.000314959, 0.0),
    19: (0.0, 0.000918979, 0.0),
    20: (0.0, -0.000301972, 0.0),
    21: (0.0, 0.000122286, 0.0),
    22: (0.0, 3.61097e-10, 0.0),
    23: (0.0, -2.33784e-10, 0.0),
    24: (0.0, 7.88303e-11, 0.0),
    25: (0.0, -0.000983303, -4.80768e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.718, 2.47, 1.84666),  # 1
    (57.14, 0.1, None),
    (28.082, 0.7, 1.65412),
    (15.535, 0.71, None),
    (16.135, 3.81, 1.497),  # 5
    (-111.432, 0.1, None),
    (12.56, 3.28, 1.497),
    (9264.11, 0.1, None),
    (23.767, 2.95, 1.618),
    (-17.82, 0.7, 1.72047),  # 10
    (14.919, 0.94, None),
    (0.0, -0.22, None),
    (36.855, 0.7, 1.90366),
    (6.199, 2.19, 1.618),
    (13.8, 0.1, None),  # 15
    (7.064, 3.86, 1.497),
    (-1661.525, 5.38, None),
    (-7.343, 0.7, 1.497),
    (26.316, 2.07, None),
    (14.001, 4.5, 1.58364),  # 20
    (-8.579, 3.08, None),
    (-9.265, 0.7, 1.497),
    (10.893, 2.23, None),
    (-15.074, 1.42, 1.53368),
    (-20.788, 0.76, None),  # 25
    (0.0, 0.38, 1.5164),
    (0.0, 0.3, None),  # 27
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
