"""Microscope objective for a close object, 12 elements, 7.78 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.39  # no value depends on it
DISTANCE = 15.9129  # of the object

ASPHERES = {  # surface: K, A4
    2: (-2.852, 0.0),
    3: (0.0, 3.99545e-06),
    4: (0.0, -0.000180111),
    5: (0.023, -0.000198268),
    8: (-2.944, 1.69124e-05),
    16: (-0.579, -6.22198e-05),
    17: (0.0, 1.32946e-05),
    18: (-1.194, 2.27221e-07),
    19: (0.0, 5.73551e-06),
    20: (0.0, 2.95534e-06),
    21: (0.0, -1.18942e-06),
    22: (0.0, 2.62449e-06),
    23: (0.0, -2.59746e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (32.668, 3.43, 1.84666),  # 1
    (-16.839, 0.79, None),
    (-14.534, 0.7, 1.58364),
    (13.753, 0.35, None),
    (13.429, 3.98, 1.497),  # 5
    (-19.967, 0.1, None),
    (15.031, 3.74, 1.497),
    (-17.691, 0.3, None),
    (17.346, 2.79, 1.618),
    (-12.239, 0.7, 1.72047),  # 10
    (9.694, 1.03, None),
    (0.0, 1.14, None),
    (-19.591, 0.7, 1.72047),
    (7.666, 2.09, 1.618),
    (39.824, 5.19, None),  # 15
    (13.644, 5.65, 1.497),
    (-18.626, 3.78, None),
    (18.113, 2.84, 1.6349),
    (-72.883, 4.98, None),
    (-17.228, 0.7, 1.53368),  # 20
    (19.172, 1.78, None),
    (-13.391, 0.84, 1.53368),
    (32.664, 0.8, None),
    (0.0, 0.38, 1.5164),
    (0.0, 0.3, None),  # 25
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
print(json.dumps(out))
