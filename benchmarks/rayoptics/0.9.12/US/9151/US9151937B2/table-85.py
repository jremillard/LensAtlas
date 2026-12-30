"""Microscope objective for a close object, 11 elements, 6.09 mm, magnification 2.58, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.3  # no value depends on it
DISTANCE = 3.5947  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-12.202, 0.00184539, 0.00037279, -1.11934e-05, 0.0),
    2: (-1.452, 0.000142284, -2.93804e-05, 1.26134e-05, 0.0),
    3: (-0.043, 0.000243901, -5.83025e-06, 2.13535e-06, 0.0),
    4: (-234.585, 0.000356864, 4.51097e-05, 6.12625e-07, 0.0),
    5: (-2.94, -0.000889164, -7.32674e-05, -4.90767e-06, 0.0),
    6: (4.395, 2.86421e-05, -8.09298e-05, -2.56197e-06, 0.0),
    14: (-0.616, -0.000485884, -3.21813e-06, -2.60788e-07, 0.0),
    15: (0.121, 3.77898e-05, -2.13024e-05, 5.5809e-07, 0.0),
    16: (-0.444, 0.00249937, -2.65748e-05, -3.54361e-06, 0.0),
    17: (0.0, 0.0015349, 0.000115188, -1.26803e-05, 0.0),
    18: (-55.238, -0.00046382, -5.2303e-05, 4.9787e-07, 3.80003e-08),
    19: (-0.135, 7.414e-05, 7.36376e-06, -1.55794e-06, 3.62379e-08),
    20: (-1.532, -0.000800176, 6.1399e-05, 2.02773e-06, -7.50573e-10),
    21: (-0.303, -0.00775557, 1.59034e-05, -1.60847e-06, -3.30506e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.514, 1.29, 1.53368),  # 1
    (-11.922, 0.05, None),
    (5.778, 1.67, 1.6349),
    (-29.284, 0.05, None),
    (4.017, 1.87, 1.497),  # 5
    (-15.57, 0.05, None),
    (34.714, 1.69, 1.618),
    (-3.637, 0.5, 1.72047),
    (6.126, 0.5, None),
    (0.0, 0.57, None),  # 10
    (-4.026, 0.5, 1.72047),
    (6.286, 2.41, 1.618),
    (-4.605, 0.05, None),
    (4.993, 3.09, 1.497),
    (-10.575, 4.34, None),  # 15
    (-3.072, 0.5, 1.58364),
    (12.916, 3.27, None),
    (34.808, 2.4, 1.6349),
    (-5.789, 0.05, None),
    (5.466, 3.3, 1.53368),  # 20
    (2.769, 2.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 1.21, None),  # 23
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
