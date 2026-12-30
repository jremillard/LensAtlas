"""Microscope objective for a close object, 14 elements, 8.95 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.45  # no value depends on it
DISTANCE = 30.0197  # of the object

ASPHERES = {  # surface: K, A4, A6
    6: (0.102, -3.11348e-06, 0.0),
    9: (0.0, 7.09963e-05, 0.0),
    17: (-0.579, -0.000162833, 0.0),
    18: (0.0, -0.000259299, 0.0),
    19: (0.0, 2.69659e-05, 0.0),
    20: (0.0, 0.000559803, 0.0),
    21: (0.0, -0.000263419, 0.0),
    22: (0.0, 0.000185257, 0.0),
    23: (0.0, 1.30466e-10, 0.0),
    24: (0.0, -4.02512e-11, 0.0),
    25: (0.0, 1.98197e-11, 0.0),
    26: (0.0, -0.000791121, -7.745e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.347, 0.7, 1.834),  # 1
    (19.857, 2.68, 1.84666),
    (82.525, 0.1, None),
    (28.223, 0.7, 1.65412),
    (13.598, 0.1, None),  # 5
    (13.218, 4.13, 1.497),
    (-426.276, 0.1, None),
    (12.661, 3.24, 1.497),
    (-620.123, 0.1, None),
    (23.276, 3.03, 1.618),  # 10
    (-15.973, 0.7, 1.72047),
    (14.351, 0.94, None),
    (0.0, -0.12, None),
    (52.229, 0.7, 1.90366),
    (6.517, 2.05, 1.618),  # 15
    (14.011, 0.1, None),
    (7.279, 3.7, 1.497),
    (-52.147, 6.22, None),
    (-8.485, 0.7, 1.497),
    (18.496, 2.19, None),  # 20
    (16.238, 3.38, 1.58364),
    (-8.208, 3.48, None),
    (-14.03, 0.8, 1.497),
    (10.694, 2.34, None),
    (-13.561, 0.7, 1.53368),  # 25
    (-32.525, 1.56, None),
    (0.0, 0.38, 1.5164),
    (0.0, 0.3, None),  # 28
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
radius, thickness, index = ROWS[1]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[10]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[14]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[16]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
radius, thickness, index = ROWS[18]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)], first=19))
radius, thickness, index = ROWS[20]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
radius, thickness, index = ROWS[22]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)], first=23))
radius, thickness, index = ROWS[24]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[25][0], 0.0, None)], first=25))
print(json.dumps(out))
