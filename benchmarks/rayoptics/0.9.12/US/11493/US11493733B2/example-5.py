"""Miniature camera lens, 8 elements, 3.95 mm, f/1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1101, -0.0096, -0.00413, 0.004274, -0.04675, 0.10752, -0.13169, 0.089225, -0.03232, 0.004856),
    2: (-8.9013, -0.05134, -0.121, 0.59678, -1.3574, 1.9549, -1.8468, 1.0985, -0.37157, 0.054378),
    3: (-2.4561, -0.03984, -0.24277, 0.96273, -1.6087, 1.2334, 0.19207, -1.2435, 1.0034, -0.28246),
    4: (-4.0487, 0.12952, -0.88787, 2.6143, -5.1617, 6.6922, -5.0626, 1.3397, 0.95428, -0.57943),
    5: (-9.5004, 0.1535, -0.74594, 1.978, -4.4737, 7.6752, -9.0434, 6.4746, -1.996, -0.01205),
    6: (-3.6746, 0.001503, -0.06999, -0.11888, 1.5387, -6.5932, 15.492, -20.819, 15.061, -4.5155),
    7: (66.9608, -0.098, 0.14501, -1.565, 7.3546, -21.73, 40.369, -45.707, 28.724, -7.5971),
    8: (57.864, -0.13114, -0.05804, 0.24711, -1.7895, 5.3893, -8.8707, 8.5874, -4.6504, 1.1076),
    9: (99.0, -0.20894, 0.14811, -0.11683, -1.1413, 3.8477, -5.8531, 4.9362, -2.2405, 0.41475),
    10: (38.4843, -0.19972, 0.1525, 0.27566, -1.7339, 3.6853, -4.3411, 2.96, -1.1019, 0.17476),
    11: (-99.0, -0.13387, -0.14809, 1.1751, -3.0094, 4.3431, -3.807, 1.9736, -0.55078, 0.063602),
    12: (-98.3749, -0.1106, -0.31422, 1.29, -2.5495, 3.0331, -2.2601, 1.0305, -0.26161, 0.028234),
    13: (34.2666, -0.00865, -0.30558, 0.71461, -1.0101, 0.88674, -0.50196, 0.17812, -0.03601, 0.0032),
    14: (-9.2588, 0.012885, -0.0694, 0.083034, -0.03632, -0.01244, 0.020465, -0.00883, 0.001705, -0.00013),
    15: (-1.033, -0.26846, 0.25462, -0.21151, 0.14906, -0.06743, 0.018537, -0.00303, 0.000272, -1e-05),
    16: (-13.022, -0.14224, 0.11334, -0.07103, 0.03199, -0.01007, 0.002124, -0.00028, 2.19e-05, -7.4e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8251, 0.66, 1.55),  # 1
    (10.0113, 0.1213, None),
    (7.7026, 0.235, 1.67),
    (3.5226, 0.0523, None),
    (3.1352, 0.23, 1.67),  # 5
    (3.1379, 0.2091, None),
    (8.8954, 0.395, 1.55),
    (-9.88, 0.1438, None),
    (567.5397, 0.2329, 1.67),
    (9.269, 0.1513, None),  # 10
    (-49.5263, 0.2875, 1.67),
    (-62.8292, 0.1387, None),
    (10.1945, 0.415, 1.55),
    (-1.8993, 0.3442, None),
    (-3.3936, 0.3276, 1.54),  # 15
    (1.6689, 0.2617, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5145, None),  # 18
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
