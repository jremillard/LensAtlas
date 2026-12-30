"""Microscope objective for a close object, 12 elements, 6.48 mm, magnification 2, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.32  # no value depends on it
DISTANCE = 20.9021  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 9.39832e-05, 0.0),
    2: (0.0, 2.63124e-05, 0.0),
    3: (1.034, -8.38701e-05, 0.0),
    6: (0.0, 0.000234844, 0.0),
    14: (-0.579, -0.00016109, 0.0),
    15: (0.0, 9.62591e-05, 0.0),
    16: (0.0, -0.000220378, 0.0),
    17: (0.0, 0.000144465, 0.0),
    18: (0.0, 5.22295e-05, 0.0),
    19: (0.0, -0.000167837, 0.0),
    20: (0.0, 0.000206606, 0.0),
    21: (0.0, -0.000179135, 0.0),
    22: (0.0, -0.000113764, 0.0),
    23: (0.0, -0.000619905, -1.16506e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.255, 1.4, 1.84666),  # 1
    (49.454, 0.1, None),
    (15.934, 1.56, 1.497),
    (49.074, 0.1, None),
    (8.678, 2.6, 1.497),  # 5
    (24.865, 0.1, None),
    (16.464, 2.59, 1.62041),
    (-16.18, 0.71, 1.72047),
    (20.086, 0.5, None),
    (0.0, -0.14, None),  # 10
    (16.335, 0.77, 1.90366),
    (4.955, 2.54, 1.62041),
    (13.367, 0.1, None),
    (8.375, 3.54, 1.497),
    (12.841, 5.26, None),  # 15
    (18.465, 1.08, 1.497),
    (20.987, 1.6, None),
    (17.258, 3.54, 1.58364),
    (-13.619, 2.16, None),
    (-7.11, 0.8, 1.497),  # 20
    (6.864, 4.38, None),
    (38.244, 1.35, 1.53368),
    (40.675, 1.79, None),
    (0.0, 0.38, 1.5164),
    (0.0, 0.31, None),  # 25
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
radius, thickness, index = ROWS[7]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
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
