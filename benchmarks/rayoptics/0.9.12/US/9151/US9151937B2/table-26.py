"""Microscope objective for a close object, 13 elements, 4.53 mm, magnification 2.55, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.23  # no value depends on it
DISTANCE = 15.8031  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 2.15858e-05, 0.0),
    2: (0.0, 5.89518e-05, 0.0),
    5: (1.031, 4.92091e-05, 0.0),
    8: (0.0, 0.000143893, 0.0),
    16: (-0.579, 1.23991e-05, 0.0),
    17: (0.0, -0.000144605, 0.0),
    18: (0.0, -9.44986e-05, 0.0),
    19: (0.0, 2.20099e-08, 0.0),
    20: (0.0, -0.00020997, 0.0),
    21: (0.0, 0.000131063, 0.0),
    22: (0.0, -4.92137e-11, 0.0),
    23: (0.0, -3.04317e-10, 0.0),
    24: (0.0, -4.31877e-12, 0.0),
    25: (0.0, -0.00103058, -5.12548e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (35.723, 2.54, 1.84666),  # 1
    (-51.097, 0.1, None),
    (36.176, 0.71, 1.65412),
    (20.906, 0.7, None),
    (23.037, 3.88, 1.497),  # 5
    (-48.688, 0.1, None),
    (28.972, 4.09, 1.497),
    (-14.465, 0.1, None),
    (-30.479, 2.71, 1.618),
    (-11.008, 0.7, 1.72047),  # 10
    (-45.001, 0.0, None),
    (0.0, 0.36, None),
    (142.278, 0.7, 1.90366),
    (7.974, 3.29, 1.618),
    (42.037, 0.1, None),  # 15
    (9.42, 4.5, 1.497),
    (50.449, 11.08, None),
    (-10.686, 0.7, 1.497),
    (14.658, 2.13, None),
    (8.921, 3.26, 1.58364),  # 20
    (-11.441, 2.2, None),
    (-6.836, 0.7, 1.497),
    (17.063, 2.85, None),
    (-7.53, 1.89, 1.53368),
    (-23.262, 1.2, None),  # 25
    (0.0, 0.3, 1.5164),
    (0.0, 0.31, None),  # 27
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
