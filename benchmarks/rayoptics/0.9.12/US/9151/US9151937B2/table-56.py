"""Microscope objective for a close object, 13 elements, 7.72 mm, magnification 1.56, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.39  # no value depends on it
DISTANCE = 24.7629  # of the object

ASPHERES = {  # surface: K, A4, A6
    5: (-0.513, -1.39397e-05, 0.0),
    8: (0.0, 7.69283e-05, 0.0),
    16: (-0.579, -0.000127245, 0.0),
    17: (0.0, -0.000200147, 0.0),
    18: (0.0, -0.000196482, 0.0),
    19: (0.0, -5.46173e-07, 0.0),
    20: (0.0, -4.97701e-05, 0.0),
    21: (0.0, 5.00869e-05, 0.0),
    22: (0.0, -0.000131586, 0.0),
    23: (0.0, -0.000181687, 0.0),
    24: (0.0, -0.000330547, 0.0),
    25: (0.0, -0.000369284, -2.84789e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.916, 1.51, 1.60999),  # 1
    (44.302, 0.0, 1001.0),
    (44.30278, 0.2, 1.63762),
    (44.214, 0.75, None),
    (11.892, 4.5, 1.497),  # 5
    (-75.023, 0.1, None),
    (16.979, 2.78, 1.497),
    (35.199, 0.71, None),
    (19.063, 2.75, 1.618),
    (-18.581, 0.77, 1.72047),  # 10
    (33.626, 1.26, None),
    (0.0, 0.3, None),
    (29.197, 0.83, 1.90366),
    (5.383, 1.47, 1.618),
    (9.288, 0.91, None),  # 15
    (6.872, 3.01, 1.497),
    (12.602, 1.91, None),
    (-9.053, 3.06, 1.497),
    (-10.553, 0.91, None),
    (12.072, 3.9, 1.58364),  # 20
    (-24.825, 1.94, None),
    (-19.526, 1.01, 1.497),
    (11.127, 7.48, None),
    (-59.537, 1.12, 1.53368),
    (19.034, 1.1, None),  # 25
    (0.0, 0.38, 1.5164),
    (0.0, 0.41, None),  # 27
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
radius, thickness, index = ROWS[2]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[9]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[12]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[13]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
print(json.dumps(out))
