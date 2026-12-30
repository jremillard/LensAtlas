"""Microscope objective for a close object, 13 elements, 8.25 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.41  # no value depends on it
DISTANCE = 16.317  # of the object

ASPHERES = {  # surface: K, A4
    2: (-3.277, 0.0),
    3: (0.0, 8.48353e-05),
    4: (0.0, -0.000101898),
    5: (-0.286, -0.000138466),
    8: (-5.555, 4.80018e-05),
    16: (-0.579, 0.000125353),
    17: (0.0, 0.000220448),
    18: (0.0, 0.000334293),
    19: (0.0, 0.000143266),
    20: (-4.552, 0.000256841),
    21: (0.0, 0.000284837),
    22: (0.0, 0.00027306),
    23: (0.0, -0.000916648),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (35.018, 3.51, 1.84666),  # 1
    (-16.16, 0.79, None),
    (-14.606, 0.7, 1.58364),
    (12.706, 0.3, None),
    (10.54, 4.39, 1.497),  # 5
    (-25.094, 0.1, None),
    (18.037, 3.48, 1.497),
    (-15.488, 0.3, None),
    (17.578, 2.82, 1.618),
    (-11.708, 0.71, 1.72047),  # 10
    (8.764, 1.28, None),
    (0.0, 0.86, None),
    (-50.664, 1.06, 1.72047),
    (6.843, 3.93, 1.618),
    (22.209, 3.2, None),  # 15
    (18.515, 3.84, 1.497),
    (-19.905, 0.36, None),
    (61.312, 2.44, 1.497),
    (-138.576, 1.98, None),
    (16.819, 3.04, 1.6349),  # 20
    (-44.496, 5.21, None),
    (-6.697, 0.83, 1.53368),
    (12.737, 1.65, None),
    (91.429, 0.7, 1.53368),
    (100.508, 0.51, None),  # 25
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
