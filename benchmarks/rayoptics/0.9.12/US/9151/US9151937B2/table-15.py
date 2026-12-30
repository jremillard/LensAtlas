"""Microscope objective for a close object, 11 elements, 8.84 mm, magnification 1.05, NA 0.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.44  # no value depends on it
DISTANCE = 15.9811  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.000114998, 0.0),
    2: (0.0, 0.000187722, 0.0),
    6: (0.0, 7.02747e-05, 0.0),
    14: (-0.579, -8.56059e-05, 0.0),
    15: (0.0, -4.50576e-05, 0.0),
    16: (0.0, 6.70751e-05, 0.0),
    17: (0.0, 3.13794e-05, 0.0),
    18: (0.0, 0.000345712, 0.0),
    19: (0.0, 0.000355414, 0.0),
    20: (0.0, 0.000217628, 0.0),
    21: (0.0, -0.000239642, -9.62165e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.425, 1.99, 1.84666),  # 1
    (26.052, 2.15, None),
    (78.603, 2.65, 1.497),
    (-23.793, 0.1, None),
    (20.854, 2.93, 1.497),  # 5
    (-28.805, 0.97, None),
    (10.233, 3.22, 1.618),
    (-14.403, 0.7, 1.72047),
    (6.263, 1.54, None),
    (0.0, 2.59, None),  # 10
    (-23.449, 1.1, 1.90366),
    (23.82, 4.5, 1.618),
    (-13.224, 0.1, None),
    (20.191, 4.92, 1.497),
    (-12.021, 2.06, None),  # 15
    (16.842, 2.97, 1.58364),
    (-61.09, 2.44, None),
    (-13.902, 0.7, 1.497),
    (22.93, 2.41, None),
    (-7.006, 0.7, 1.53368),  # 20
    (42.359, 2.7, None),
    (0.0, 0.3, 1.5164),
    (0.0, 0.31, None),  # 23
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
print(json.dumps(out))
