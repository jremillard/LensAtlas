"""Miniature camera lens, 8 elements, 4.32 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0542, 0.0011235, -0.018613, 0.065064, -0.13514, 0.16963, -0.13273, 0.06305, -0.016713, 0.0018895),
    2: (-15.881, -0.021162, 0.00058782, -0.0032912, 0.034185, -0.057277, 0.045979, -0.0196, 0.0039615, -0.00021481),
    3: (-55.2798, -0.013064, 0.00062845, 0.03884, -0.069118, 0.10649, -0.12235, 0.088019, -0.034501, 0.0056976),
    4: (-4.4817, -0.0062565, 0.0016257, -0.0079128, 0.048669, -0.11902, 0.1336, -0.086468, 0.029777, -0.0043502),
    5: (-0.4277, -0.053569, -0.024376, 0.067944, -0.26138, 0.57946, -0.76618, 0.59766, -0.25291, 0.044347),
    6: (-0.4049, -0.038672, 0.030664, -0.19512, 0.67152, -1.3762, 1.7656, -1.3602, 0.57779, -0.10346),
    7: (80.3765, -0.030733, 0.0084393, -0.060639, 0.10312, -0.077572, -0.05282, 0.14842, -0.10781, 0.028222),
    8: (-19.5691, -0.036123, -0.0058892, -0.0057753, -0.0064187, 0.026795, -0.045277, 0.038651, -0.01699, 0.0031593),
    9: (-99.0, -0.034692, 0.004518, -0.13521, 0.34448, -0.46093, 0.35418, -0.15831, 0.038124, -0.0037965),
    10: (99.0, 0.0054595, -0.13977, 0.16291, -0.11034, 0.040152, -0.0050382, -0.0010631, 0.00038981, -3.3205e-05),
    11: (1.8465, 0.059948, -0.14843, 0.12003, -0.069446, 0.024588, -0.0047827, 0.00044089, -7.5968e-06, -1.008e-06),
    12: (4.5552, -0.013485, -0.010245, -0.0013775, 0.0022124, -0.00091782, 0.00021725, -2.8042e-05, 1.6464e-06, -2.2732e-08),
    13: (-0.8055, -0.27395, 0.10525, -0.024242, 0.0041252, -0.00055758, 5.7716e-05, -4.1206e-06, 1.7462e-07, -3.254e-09),
    14: (-0.8311, -0.24201, 0.11556, -0.046216, 0.013115, -0.0024346, 0.00028556, -2.0291e-05, 7.9522e-07, -1.3171e-08),
    15: (-21.8241, -0.054386, 0.011653, -0.0012693, 8.4428e-05, -3.4424e-06, 8.6187e-08, -1.2982e-09, 1.0856e-11, -3.8937e-14),
    16: (-1.1394, -0.062348, 0.013344, -0.0019908, 0.00020504, -1.3204e-05, 5.1125e-07, -1.154e-08, 1.3988e-10, -7.0394e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8271, 0.7594, 1.54),  # 1
    (5.2553, 0.0982, None),
    (6.8033, 0.25, 1.64),
    (4.0329, 0.0896, None),
    (4.0292, 0.2516, 1.68),  # 5
    (3.8838, 0.1935, None),
    (13.275, 0.5436, 1.55),
    (-12.2336, 0.3341, None),
    (24.6886, 0.3173, 1.64),
    (42.4999, 0.2081, None),  # 10
    (7.6488, 0.4407, 1.68),
    (7.4012, 0.1993, None),
    (2.5769, 0.5085, 1.54),
    (1.819, 0.151, None),
    (4.812, 0.3146, 1.68),  # 15
    (3.4524, 0.3234, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2392, None),  # 18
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
