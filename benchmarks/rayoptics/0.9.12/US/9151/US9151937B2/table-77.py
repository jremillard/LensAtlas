"""Microscope objective for a close object, 14 elements, 5.46 mm, magnification 1.34, NA 0.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.27  # no value depends on it
DISTANCE = 2.7699  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.978, 6.83164e-05, 1.94032e-05, 1.33454e-07, 0.0),
    2: (-58.626, 0.000753903, -2.26638e-05, 1.17e-07, 0.0),
    3: (-1.266, -2.775e-05, 6.7852e-07, 4.37879e-09, 0.0),
    4: (-3.007, 1.25194e-05, 2.27427e-06, 9.94944e-10, 0.0),
    5: (0.0, 0.00012795, -1.46201e-06, -1.05504e-07, 0.0),
    6: (0.0, -0.000114481, -3.81661e-07, -1.23805e-07, 0.0),
    7: (-1.95, -9.72173e-06, -4.81006e-06, 1.46505e-07, 0.0),
    8: (-4.052, 1.27783e-05, 1.17082e-06, 9.41636e-08, 0.0),
    16: (-2.587, 7.94127e-05, 2.33251e-09, -2.69891e-08, 0.0),
    17: (0.444, -2.36239e-05, 3.53777e-07, 0.0, 0.0),
    18: (0.0, 2.69183e-05, 7.42095e-07, 0.0, 0.0),
    19: (-0.016, -7.15117e-05, -3.4975e-06, -9.15827e-10, 0.0),
    20: (-1.384, 8.3758e-05, -8.92246e-06, 7.34778e-08, 0.0),
    21: (0.0, 5.59543e-05, -9.8247e-07, 0.0, 0.0),
    22: (-9.05, 2.70247e-05, 7.50428e-07, -7.24965e-08, 1.48867e-10),
    23: (0.0, -3.00084e-05, -9.41421e-07, -1.2368e-08, -4.67028e-10),
    24: (-0.035, -0.00197646, 3.98966e-05, -7.44586e-07, -1.49643e-08),
    25: (0.0, 3.4723e-05, -6.91721e-06, -6.57343e-08, 0.0),
    26: (0.0, 3.62836e-06, 9.62479e-06, -6.05415e-07, 0.0),
    27: (-77.408, -0.001881, 3.52845e-05, -1.48363e-06, 1.10111e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.961, 2.31, 1.53368),  # 1
    (-24.609, 0.05, None),
    (17.837, 2.8, 1.84666),
    (-14.424, 1.82, None),
    (-15.035, 0.46, 1.58364),  # 5
    (3512.46, 0.05, None),
    (9.702, 3.32, 1.497),
    (-7.673, 0.99, None),
    (-31.622, 1.5, 1.618),
    (-5.784, 0.7, 1.72047),  # 10
    (9.829, 3.18, None),
    (0.0, 0.25, None),
    (-19.695, 0.7, 1.72047),
    (12.012, 1.6, 1.618),
    (-12.78, 0.05, None),  # 15
    (18.475, 2.02, 1.497),
    (-13.5, 0.05, None),
    (11.482, 2.43, 1.497),
    (-27.656, 0.49, None),
    (-13.626, 0.52, 1.58364),  # 20
    (-361.234, 1.85, None),
    (16.895, 1.87, 1.6349),
    (-23.26, 5.3, None),
    (-7.198, 0.46, 1.53368),
    (-10.33, 1.16, None),  # 25
    (-5.492, 0.5, 1.53368),
    (18.144, 2.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 0.81, None),  # 29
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
