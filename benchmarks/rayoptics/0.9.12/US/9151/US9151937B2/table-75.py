"""Microscope objective for a close object, 13 elements, 8.65 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.43  # no value depends on it
DISTANCE = 6.1514  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (-4.386, 8.13964e-05, 0.0),
    2: (-48.345, -0.000143933, -8e-08),
    3: (-0.148, 2.62435e-05, 7.46587e-08),
    4: (-2.471, 0.000113156, -3.03432e-07),
    5: (0.0, -3.28501e-05, 0.0),
    6: (0.0, 0.000186975, 1.18474e-06),
    14: (-0.451, -7.69062e-06, -1.43734e-08),
    15: (-1.249, 2.02493e-05, 4.19132e-09),
    16: (0.0, -8.45589e-06, 8.20795e-08),
    17: (-1.911, -3.58629e-05, 5.27389e-08),
    18: (-0.212, -6.84952e-05, -5.77815e-08),
    19: (0.0, -4.80004e-05, -6.13427e-08),
    20: (-6.911, 3.04669e-05, -1.68754e-07),
    21: (0.0, 1.99883e-06, -1.14266e-08),
    22: (0.0, -3.55672e-05, 1.28738e-06),
    23: (0.0, 7.7168e-05, 0.0),
    24: (0.0, 0.000141483, 1e-07),
    25: (-200.0, -0.000100622, -2.3297e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-18.167, 3.69, 1.53368),  # 1
    (-6801.076, 0.08, None),
    (21.678, 6.12, 1.84666),
    (-284.362, 0.36, None),
    (12.76, 5.89, 1.497),  # 5
    (-83.302, 2.65, None),
    (-13.598, 1.64, 1.59522),
    (-8.48, 0.7, 1.72047),
    (110.487, 4.96, None),
    (0.0, 0.8, None),  # 10
    (-48.292, 0.7, 1.72047),
    (19.168, 3.57, 1.618),
    (-22.873, 0.05, None),
    (28.235, 4.2, 1.497),
    (-20.667, 0.05, None),  # 15
    (30.523, 4.86, 1.497),
    (-26.992, 2.22, None),
    (-43.57, 1.92, 1.58364),
    (28.439, 3.33, None),
    (37.236, 3.81, 1.6349),  # 20
    (-37.308, 12.91, None),
    (-11.417, 0.7, 1.53368),
    (-54.62, 3.52, None),
    (-15.141, 1.0, 1.53368),
    (52.853, 1.42, None),  # 25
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
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
print(json.dumps(out))
