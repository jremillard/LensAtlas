"""Microscope objective for a close object, 15 elements, 9.91 mm, magnification 1.32, NA 0.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.5  # no value depends on it
DISTANCE = 6.3234  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.539, 1.48943e-05, -3.89277e-07, -3.16495e-10),
    2: (-2.553, 8.2643e-05, -3.70903e-07, -4.3529e-10),
    3: (0.0, 5.57538e-06, 3.09183e-09, -7.06884e-12),
    4: (-0.148, 1.09741e-05, 4.10988e-08, -1.79459e-11),
    5: (-0.223, 2.76548e-06, 9.37309e-08, 1.06388e-10),
    6: (-29.473, -5.12018e-06, -1.66723e-08, 2.66467e-10),
    7: (-2.649, 2.86256e-06, 6.93196e-08, 2.245e-10),
    8: (0.0, 4.46646e-06, 2.43563e-08, 0.0),
    9: (0.0, -6.36933e-06, -6.2724e-09, 0.0),
    10: (-3.004, 8.21883e-06, 8.91877e-08, 6.92116e-11),
    18: (0.0, 5.1061e-06, -7.42857e-08, -1.54961e-11),
    19: (0.0, 3.08416e-06, 2.252e-08, -1.04e-10),
    20: (0.0, 4.03758e-06, 3.78128e-09, -8.78028e-11),
    21: (0.001, -8.30957e-06, -7.7792e-08, -7.0665e-12),
    22: (0.0, 1.08913e-06, -3.06879e-08, -1.47637e-11),
    23: (-1487.5, 1.34349e-06, 1.87699e-08, 1.46137e-11),
    24: (-1.292, 4.79292e-06, 9.60595e-10, 1.17371e-10),
    25: (-27.655, 6.98089e-06, 1.06437e-08, 0.0),
    26: (-0.383, -7.30149e-05, 4.72395e-07, -3.56824e-09),
    27: (0.0, 3.5915e-05, -3.31847e-07, -8.89867e-10),
    28: (0.0, 5.68566e-05, 0.0, 0.0),
    29: (-1058.583, -0.00012643, -5.45019e-09, 6.66594e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.255, 2.6, 1.53368),  # 1
    (-14.196, 1.24, None),
    (101.41, 6.01, 1.84666),
    (-20.773, 6.49, None),
    (-16.458, 1.5, 1.58364),  # 5
    (115.582, 0.05, None),
    (25.167, 4.74, 1.497),
    (-58.962, 0.05, None),
    (108.206, 3.9, 1.497),
    (-18.035, 2.69, None),  # 10
    (262.42, 3.93, 1.618),
    (-14.956, 0.59, 1.72047),
    (30.541, 6.11, None),
    (0.0, 1.38, None),
    (-26.136, 0.63, 1.72047),  # 15
    (63.605, 2.51, 1.618),
    (-37.61, 0.05, None),
    (76.408, 4.37, 1.497),
    (-22.777, 0.05, None),
    (44.456, 5.2, 1.497),  # 20
    (-44.738, 3.37, None),
    (-32.651, 0.69, 1.58364),
    (-325.19, 0.05, None),
    (27.615, 4.73, 1.6349),
    (-102.253, 19.8, None),  # 25
    (-14.459, 0.7, 1.53368),
    (-111.0, 2.16, None),
    (-17.656, 1.1, 1.53368),
    (110.376, 1.2, None),
    (0.0, 0.3, 1.5164),  # 30
    (0.0, 0.5, None),  # 31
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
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
radius, thickness, index = ROWS[25]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[26][0], 0.0, None)], first=26))
radius, thickness, index = ROWS[27]
out["f_element15"] = focal_length(build([(radius, thickness, index), (ROWS[28][0], 0.0, None)], first=28))
print(json.dumps(out))
