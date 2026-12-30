"""Miniature camera lens, 8 elements, 4.54 mm, f/1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0098, 0.0011487, -0.019242, 0.068011, -0.14283, 0.18128, -0.14343, 0.068891, -0.018465, 0.0021107),
    2: (-15.4061, -0.023077, 0.00066939, -0.0039138, 0.042452, -0.074276, 0.062264, -0.027718, 0.0058501, -0.00033127),
    3: (-89.7526, -0.012562, 0.00059264, 0.035917, -0.062679, 0.094697, -0.10669, 0.075269, -0.028932, 0.0046853),
    4: (-4.62, -0.0062906, 0.0016391, -0.0079993, 0.049335, -0.12098, 0.13617, -0.08837, 0.030515, -0.0044701),
    5: (-1.5256, -0.054162, -0.024782, 0.069456, -0.26867, 0.59891, -0.79628, 0.62457, -0.26575, 0.046856),
    6: (-0.9026, -0.040284, 0.032601, -0.21172, 0.74369, -1.5555, 2.0369, -1.6016, 0.69434, -0.12689),
    7: (7.4582, -0.030741, 0.0084424, -0.060669, 0.10318, -0.077629, -0.052865, 0.14856, -0.10793, 0.028257),
    8: (3.8601, -0.033378, -0.0052307, -0.0049308, -0.0052677, 0.021138, -0.034334, 0.028174, -0.011904, 0.0021279),
    9: (-99.0, -0.033775, 0.00434, -0.12816, 0.32216, -0.42533, 0.32247, -0.14222, 0.033794, -0.0033205),
    10: (99.0, 0.0049983, -0.12244, 0.13654, -0.088485, 0.03081, -0.0036991, -0.00074683, 0.00026202, -2.1356e-05),
    11: (-92.5483, 0.055945, -0.13382, 0.10454, -0.058429, 0.019985, -0.0037553, 0.00033442, -5.5666e-06, -7.1352e-07),
    12: (9.2252, -0.013004, -0.0097024, -0.0012811, 0.0020205, -0.00082313, 0.00019133, -2.4253e-05, 1.3983e-06, -1.8959e-08),
    13: (-0.6139, -0.24873, 0.091054, -0.019984, 0.0032402, -0.00041731, 4.1159e-05, -2.8e-06, 1.1306e-07, -2.0075e-09),
    14: (-0.8011, -0.2133, 0.095616, -0.035899, 0.0095639, -0.0016668, 0.00018354, -1.2243e-05, 4.5046e-07, -7.0043e-09),
    15: (-1.5773, -0.016032, 0.00081543, 0.00019562, -2.952e-05, 1.9067e-06, -6.7457e-08, 1.3442e-09, -1.4143e-11, 6.1161e-14),
    16: (-0.7732, -0.026439, 0.0039156, -0.00057579, 6.2821e-05, -3.9497e-06, 1.4092e-07, -2.8448e-09, 3.0378e-11, -1.3361e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8051, 0.8034, 1.54),  # 1
    (6.9784, 0.0939, None),
    (9.1759, 0.25, 1.64),
    (4.4024, 0.1189, None),
    (4.3549, 0.2507, 1.68),  # 5
    (4.1516, 0.2097, None),
    (19.8307, 0.5392, 1.55),
    (-13.5627, 0.3986, None),
    (-436.0271, 0.3419, 1.64),
    (-176.3416, 0.163, None),  # 10
    (8.0718, 0.4369, 1.68),
    (9.1138, 0.2902, None),
    (3.0804, 0.4661, 1.54),
    (2.026, 0.1787, None),
    (18.9338, 0.3039, 1.68),  # 15
    (5.2068, 0.2435, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1593, None),  # 18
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))
