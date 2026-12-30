"""Miniature camera lens, 7 elements, 4.38 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.402, -0.01355, -0.0068375, -0.015368, 0.026046, -0.032367, 0.021715, -0.0076164, 0.0013451, -9.5042e-05),
    2: (-84.6213, 0.041831, -0.16761, 0.23208, -0.17293, 0.071399, -0.013991, 3.9498e-05, 0.0004244, -4.6059e-05),
    3: (37.4579, 0.035342, -0.10557, 0.12918, -0.02039, -0.076277, 0.076658, -0.034639, 0.0078336, -0.0007091),
    4: (39.0027, -0.097973, 0.24912, -0.43951, 0.53454, -0.45291, 0.25781, -0.093416, 0.0194, -0.0017492),
    5: (-2.2688, -0.15619, 0.21268, -0.46548, 0.85598, -1.1108, 0.98129, -0.55751, 0.18184, -0.025735),
    6: (-0.0825, -0.060041, -0.14808, 0.54761, -1.2811, 2.0168, -2.0313, 1.2237, -0.39816, 0.053346),
    7: (46.4426, 0.042228, 0.026027, -0.22995, 0.99269, -2.4358, 3.5943, -3.1517, 1.5111, -0.30457),
    8: (-19.6497, 0.016069, -0.10888, 0.64835, -2.2786, 5.0231, -6.9524, 5.8953, -2.7996, 0.57458),
    9: (6.0903, -0.046057, -0.13805, 0.87363, -3.285, 7.1192, -9.4743, 7.5607, -3.3244, 0.61865),
    10: (70.3353, -0.10294, -0.12762, 0.51095, -0.92867, 0.97445, -0.62771, 0.24212, -0.050778, 0.0044872),
    11: (-90.7042, -0.051534, -0.094906, 0.12051, -0.022185, -0.1332, 0.1666, -0.092663, 0.025619, -0.0028196),
    12: (2.8941, 0.07236, -0.1524, 0.15408, -0.10542, 0.047757, -0.014244, 0.0026984, -0.0002933, 1.3857e-05),
    13: (0.0222, -0.11581, 0.020419, 0.023914, -0.01308, 0.0031883, -0.00044875, 3.7694e-05, -1.7633e-06, 3.5513e-08),
    14: (0.0205, -0.18425, 0.10395, -0.045571, 0.014236, -0.0029971, 0.00041008, -3.4712e-05, 1.6449e-06, -3.3293e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.063, 0.5948, 1.55),  # 1
    (6.4685, 0.0342, None),
    (10.4252, 0.5468, 1.55),
    (20.0019, 0.03, None),
    (2.0542, 0.2354, 1.67),  # 5
    (1.6947, 0.1605, None),
    (7.7784, 0.4852, 1.54),
    (-8.7372, 0.4773, None),
    (-4.4688, 0.4453, 1.67),
    (-12.1079, 0.1179, None),  # 10
    (6.9646, 0.674, 1.65),
    (-7.2532, 0.3313, None),
    (-3.3949, 0.3, 1.54),
    (3.5335, 0.4122, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.3151, None),  # 16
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
