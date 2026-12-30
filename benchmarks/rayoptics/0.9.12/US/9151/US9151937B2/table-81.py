"""Microscope objective for a close object, 13 elements, 4.27 mm, magnification 2, NA 0.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.21  # no value depends on it
DISTANCE = 2.5018  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.000199427, 0.0),
    3: (0.0, -0.000399767, 0.0),
    7: (0.0, -0.000257298, 0.0),
    8: (0.0, 0.000427793, 0.0),
    16: (0.0, -0.000236647, 0.0),
    17: (0.0, -2.67152e-05, 0.0),
    18: (0.0, 2.23589e-09, 0.0),
    19: (0.0, -2.43051e-09, 0.0),
    20: (0.0, -0.000176676, 0.0),
    21: (0.0, -0.00041681, 0.0),
    22: (0.0, -0.000289542, 0.0),
    25: (0.0, -0.00087689, 6.34071e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.999, 2.5, 1.53368),  # 1
    (-7.791, 0.1, None),
    (26.421, 2.58, 1.84666),
    (-8.717, 0.45, None),
    (-16.546, 0.5, 1.58364),  # 5
    (7.49, 0.18, None),
    (7.494, 3.51, 1.497),
    (-6.731, 0.1, None),
    (8.184, 2.6, 1.618),
    (-9.417, 0.7, 1.72047),  # 10
    (5.248, 1.23, None),
    (0.0, 1.08, None),
    (-8.12, 0.7, 1.72047),
    (263.853, 2.25, 1.618),
    (-8.897, 0.05, None),  # 15
    (14.031, 3.32, 1.497),
    (-8.26, 0.05, None),
    (16.86, 1.79, 1.497),
    (32.221, 0.8, None),
    (38.453, 0.5, 1.58364),  # 20
    (8.351, 3.63, None),
    (6.933, 2.65, 1.6349),
    (26.183, 4.93, None),
    (-6.0, 0.5, 1.53368),
    (12.318, 2.01, None),  # 25
    (0.0, 0.3, 1.5164),
    (0.0, 0.5, None),  # 27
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
