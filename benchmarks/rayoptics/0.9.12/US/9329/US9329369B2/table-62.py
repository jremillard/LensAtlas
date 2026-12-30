"""Microscope objective for a close object, 13 elements, 8.92 mm, magnification 3.56, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.45  # no value depends on it
DISTANCE = 1.634  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.475, -0.000884441, 6.04064e-05, -5.76698e-06, 0.0),
    2: (-0.958, -0.000668132, 5.04103e-06, -1.03257e-07, 0.0),
    3: (-0.479, 2.66301e-05, 2.47046e-07, 1.70474e-09, 0.0),
    4: (-2.726, 2.6264e-05, 1.67016e-06, -5.41971e-09, 0.0),
    5: (-2345.875, -5.83422e-06, -4.85118e-08, 0.0, 0.0),
    6: (-0.006, 8.68836e-06, -4.70192e-09, 0.0, 0.0),
    7: (-2.425, -3.77595e-05, -3.84874e-07, 5.86446e-09, 0.0),
    8: (1.45, -3.05845e-05, 1.01828e-07, 1.5299e-09, 0.0),
    16: (-1.658, -1.51124e-05, 1.26975e-07, -7.28488e-10, 0.0),
    17: (0.179, -2.42938e-05, -6.94876e-08, 3.98116e-10, 0.0),
    18: (0.132, 7.07169e-06, 6.32887e-07, 9.67925e-09, 0.0),
    19: (-2.89, 8.40985e-06, -4.16581e-07, 2.92048e-09, 0.0),
    20: (-0.632, -3.89651e-06, -1.34905e-07, -9.44213e-09, 0.0),
    21: (-1.191, 5.24213e-05, -4.02486e-07, -1.05494e-09, 0.0),
    22: (-30.784, 7.94179e-05, -4.73842e-07, -3.45074e-09, 2.8053e-12),
    23: (-0.621, -4.7744e-05, -4.56224e-08, -8.13918e-11, -7.89572e-12),
    24: (-4.243, -0.000318831, 1.39907e-06, 7.38731e-09, -5.05176e-11),
    25: (-1.87, -0.000334225, 5.68135e-06, -5.42846e-08, 2.31442e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.518, 6.48, 1.53368),  # 1
    (-38.017, 0.07, None),
    (23.626, 5.62, 1.6349),
    (-13.766, 0.05, None),
    (474.79, 0.49, 1.58364),  # 5
    (31.84, 0.05, None),
    (9.994, 6.43, 1.497),
    (-22.55, 0.06, None),
    (37.796, 4.55, 1.618),
    (-9.723, 0.5, 1.72047),  # 10
    (15.791, 1.51, None),
    (0.0, 0.83, None),
    (-23.405, 0.5, 1.72047),
    (18.836, 3.04, 1.618),
    (-24.432, 0.05, None),  # 15
    (13.826, 5.68, 1.497),
    (-20.28, 9.47, None),
    (-10.093, 5.91, 1.58364),
    (-13.913, 3.08, None),
    (-9.681, 7.68, 1.58364),  # 20
    (-7.639, 3.02, None),
    (-16.165, 3.77, 1.6349),
    (-27.283, 0.05, None),
    (7.584, 5.93, 1.53368),
    (3.906, 6.0, None),  # 25
    (0.0, 0.3, 1.5164),
    (0.0, 5.82, None),  # 27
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
