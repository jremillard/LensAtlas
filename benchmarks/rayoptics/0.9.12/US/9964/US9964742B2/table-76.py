"""Microscope objective for a close object, 14 elements, 7.83 mm, magnification 1.34, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.39  # no value depends on it
DISTANCE = 4.5826  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.337, 7.81336e-05, 7.26382e-07, 2.76889e-08, 0.0),
    2: (-12.283, 0.000165761, -4.78004e-06, 1.77405e-08, 0.0),
    3: (-0.001, 2.82582e-06, 6.40852e-09, 4.3375e-09, 0.0),
    4: (-3.772, 3.7582e-05, 3.81325e-07, -1.37171e-09, 0.0),
    5: (0.0, 7.52926e-05, -1.78578e-06, -1.36686e-08, 0.0),
    6: (0.0, -5.68162e-05, -5.39505e-07, -3.4665e-08, 0.0),
    7: (-2.416, -3.38395e-05, -3.57963e-07, 2.59868e-08, 0.0),
    8: (-4.028, 2.6689e-05, 7.32902e-07, 2.65023e-08, 0.0),
    16: (-0.019, 8.97367e-05, -1.03233e-06, 7.72299e-09, 0.0),
    17: (-1.855, 1.90242e-05, -6.72839e-07, 0.0, 0.0),
    18: (0.0, 9.30171e-06, 3.12746e-07, 0.0, 0.0),
    19: (-1.268, -1.75825e-05, -1.2424e-07, 6.25523e-09, 0.0),
    20: (0.0, -2.42353e-06, -2.1599e-06, 7.78426e-09, 0.0),
    21: (0.0, 2.55273e-05, -1.61257e-08, 0.0, 0.0),
    22: (-7.622, -3.41674e-06, -3.51619e-08, 5.04095e-09, -4.72437e-11),
    23: (0.0, -8.3063e-05, 3.95126e-08, 3.41864e-09, -2.19047e-11),
    24: (0.0, -0.000673311, 3.53688e-06, 6.26103e-08, -2.8337e-09),
    25: (-31.496, -0.00020399, -1.56737e-06, -7.81513e-08, 0.0),
    26: (0.0, 0.000415201, -1.51111e-06, 1.73325e-09, 0.0),
    27: (-182.577, -0.000713102, 1.05027e-05, -1.26316e-07, -4.92836e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.594, 2.71, 1.53368),  # 1
    (-15.141, 0.05, None),
    (22.089, 3.91, 1.84666),
    (-18.712, 2.7, None),
    (-17.254, 1.1, 1.58364),  # 5
    (34.657, 0.11, None),
    (12.14, 3.83, 1.497),
    (-10.668, 1.93, None),
    (-37.991, 1.88, 1.618),
    (-6.858, 0.7, 1.72047),  # 10
    (12.533, 3.26, None),
    (0.0, 0.31, None),
    (-25.651, 0.7, 1.72047),
    (12.946, 2.21, 1.618),
    (-21.372, 0.05, None),  # 15
    (25.619, 3.07, 1.497),
    (-16.426, 0.05, None),
    (23.987, 3.45, 1.497),
    (-18.969, 0.05, None),
    (-67.273, 1.1, 1.58364),  # 20
    (23.516, 0.82, None),
    (23.296, 3.1, 1.6349),
    (-29.511, 11.11, None),
    (-16.767, 0.5, 1.53368),
    (-22.808, 1.74, None),  # 25
    (-7.454, 0.5, 1.53368),
    (39.382, 2.0, None),
    (0.0, 0.4, 1.5164),
    (0.0, 2.09, None),  # 29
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
radius, thickness, index = ROWS[25]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[26][0], 0.0, None)], first=26))
print(json.dumps(out))
