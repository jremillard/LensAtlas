"""Microscope objective for a close object, 11 elements, 4.98 mm, magnification 3.56, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it
DISTANCE = 0.8821  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.688, -0.00530828, 0.00100779, -0.000313102, 0.0),
    2: (9.824, -0.00193476, 2.83575e-05, -1.27395e-06, 0.0),
    3: (-1.316, 3.98817e-05, 1.75107e-07, 2.54238e-08, 0.0),
    4: (-5.068, 0.000122657, 6.73445e-06, -1.01603e-07, 0.0),
    5: (-2.319, -8.13599e-05, -6.40124e-06, 1.43467e-07, 0.0),
    6: (3.388, -0.000126292, -1.2741e-06, 9.0179e-08, 0.0),
    14: (-2.381, -0.000137296, 1.42467e-06, -9.01579e-09, 0.0),
    15: (-0.582, -2.02116e-05, -1.1401e-06, -9.41687e-09, 0.0),
    16: (-0.049, -0.000266503, 1.3762e-05, -2.75338e-07, 0.0),
    17: (-1.101, 0.000202237, -2.08688e-06, -2.48953e-08, 0.0),
    18: (-33.992, 0.000288723, -5.74254e-06, -5.45486e-08, -8.25069e-11),
    19: (-1.062, -0.000189497, -2.28174e-07, -1.72532e-08, -3.24889e-10),
    20: (-4.642, -0.00121065, 1.21481e-05, 1.80222e-07, -1.84008e-09),
    21: (-1.845, -0.000886076, 4.64728e-05, -1.48831e-06, 2.99535e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.039, 4.91, 1.53368),  # 1
    (-17.92, 0.05, None),
    (15.584, 4.58, 1.6349),
    (-12.462, 0.05, None),
    (6.979, 3.28, 1.497),  # 5
    (-19.498, 0.05, None),
    (39.995, 2.5, 1.618),
    (-7.177, 0.5, 1.72047),
    (9.843, 0.8, None),
    (0.0, 0.58, None),  # 10
    (-13.844, 0.5, 1.72047),
    (9.243, 2.44, 1.618),
    (-20.574, 0.05, None),
    (10.818, 3.74, 1.497),
    (-12.062, 13.98, None),  # 15
    (-6.434, 6.53, 1.58364),
    (-5.371, 3.16, None),
    (-11.488, 1.97, 1.6349),
    (-18.115, 0.27, None),
    (5.193, 3.81, 1.53368),  # 20
    (2.478, 4.35, None),
    (0.0, 0.26, 1.5164),
    (0.0, 0.91, None),  # 23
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
