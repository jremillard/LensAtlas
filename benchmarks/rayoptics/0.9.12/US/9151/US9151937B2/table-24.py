"""Microscope objective for a close object, 13 elements, 5.02 mm, magnification 2.2, NA 0.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.25  # no value depends on it
DISTANCE = 15.8007  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 1.00145e-05, 0.0),
    2: (0.0, 4.66734e-05, 0.0),
    5: (0.699, 2.24508e-05, 0.0),
    8: (0.0, 8.05284e-05, 0.0),
    16: (-0.579, 7.50799e-06, 0.0),
    17: (0.0, -8.03928e-05, 0.0),
    18: (0.0, -0.000262042, 0.0),
    19: (0.0, 2.02927e-08, 0.0),
    20: (0.0, 1.22996e-05, 0.0),
    21: (0.0, 0.000131433, 0.0),
    22: (0.0, 1.29005e-10, 0.0),
    23: (0.0, -8.96164e-11, 0.0),
    24: (0.0, 3.63415e-11, 0.0),
    25: (0.0, -0.000806302, -6.85664e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (29.347, 3.01, 1.84666),  # 1
    (-36.004, 0.1, None),
    (-397.741, 0.7, 1.65412),
    (21.124, 0.1, None),
    (19.426, 4.27, 1.497),  # 5
    (-31.982, 0.1, None),
    (20.342, 3.53, 1.497),
    (-22.961, 0.1, None),
    (-172.666, 2.93, 1.618),
    (-11.505, 0.7, 1.72047),  # 10
    (24.226, 0.79, None),
    (0.0, 0.17, None),
    (-243.374, 0.7, 1.90366),
    (9.66, 3.41, 1.618),
    (-43.351, 0.1, None),  # 15
    (11.18, 4.5, 1.497),
    (-10186.757, 8.48, None),
    (719.997, 0.7, 1.497),
    (13.006, 6.32, None),
    (13.192, 3.44, 1.58364),  # 20
    (-15.08, 3.7, None),
    (-9.43, 0.81, 1.497),
    (10.877, 2.39, None),
    (-10.747, 0.51, 1.53368),
    (-3339.876, 1.95, None),  # 25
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
