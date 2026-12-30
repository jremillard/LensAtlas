"""Microscope objective for a close object, 12 elements, 5.76 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.29  # no value depends on it
DISTANCE = 13.8039  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.000150492, -3.5478e-06),
    2: (-2.669, 0.000222005, -2.69213e-06),
    3: (0.0, 0.000310091, 0.0),
    4: (0.0, -0.000325978, 0.0),
    5: (-1.313, -0.000231327, 3.63551e-06),
    6: (-1.763, 0.000138063, -2.69269e-07),
    14: (-0.579, 0.000144838, -1.01594e-06),
    15: (0.0, 0.000279291, -6.6064e-07),
    16: (0.0, 0.000142801, 2.79003e-07),
    17: (0.0, -0.000194371, 1.98964e-06),
    18: (-2.995, 0.000202338, -3.03901e-06),
    19: (0.0, 0.000316281, -2.16676e-06),
    20: (0.0, 0.00123235, 0.0),
    21: (0.0, 0.000737586, 0.0),
    22: (0.0, 0.000178231, 0.0),
    23: (-207.247, -0.000971403, -5.03108e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (32.834, 2.51, 1.84666),  # 1
    (-14.478, 0.74, None),
    (-13.008, 0.7, 1.58364),
    (10.024, 0.11, None),
    (6.167, 4.69, 1.497),  # 5
    (-9.896, 0.16, None),
    (14.247, 2.75, 1.618),
    (-9.168, 0.89, 1.72047),
    (8.096, 1.17, None),
    (0.0, 1.16, None),  # 10
    (-9.133, 0.89, 1.72047),
    (13.575, 1.99, 1.618),
    (-13.167, 0.1, None),
    (35.94, 1.45, 1.497),
    (-35.021, 0.1, None),  # 15
    (9.242, 1.85, 1.497),
    (17.291, 2.09, None),
    (14.145, 2.0, 1.6349),
    (-39.253, 5.67, None),
    (-5.955, 0.7, 1.53368),  # 20
    (-14.9, 2.22, None),
    (-5.519, 0.9, 1.53368),
    (-70.863, 1.2, None),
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
