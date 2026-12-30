"""Miniature camera lens, 7 elements, 7.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-0.472, 0.0078387, 1.8e-05, 0.001559, -0.00067928, 0.0, 0.0, 0.0, 0.0),
    3: (-30.0, -0.0040811, 0.011059, -0.00648, 0.0015759, 0.0, 0.0, 0.0, 0.0),
    4: (16.7337, 0.011437, 0.009378, 0.020972, -0.03614, 0.033791, -0.01847, 0.0058522, -0.00084916),
    5: (-3.396, 0.01798, -0.03369, 0.098389, -0.16644, 0.22589, -0.20683, 0.11172, -0.028524),
    6: (25.0, -0.041215, -0.09847, 0.018359, 0.040431, 0.0015432, -0.02064, 0.0, 0.0),
    7: (25.0, 0.019334, -0.03044, -0.09547, 0.26392, -0.21764, 0.060721, 0.0, 0.0),
    8: (15.1889, 0.080431, 0.12442, -0.19993, 0.24188, -0.17822, 0.05368, 0.0, 0.0),
    9: (25.0, 0.0020722, 0.10026, -0.10388, 0.044957, -0.0059288, -0.00099, 0.0, 0.0),
    10: (24.9993, -0.085519, 0.004097, 0.017155, -0.037234, 0.021683, -0.00673, 0.0, 0.0),
    11: (-3.5435, -0.056728, -0.01051, 0.037433, -0.045681, 0.030255, -0.01265, 0.0030275, -0.00032514),
    12: (3.1017, 0.0045113, -0.0434, 0.054813, -0.0309, 0.009957, -0.00194, 0.00021629, -1.0321e-05),
    13: (1.3252, 0.070776, -0.10659, 0.071134, -0.025688, 0.005549, -0.00072, 5.1041e-05, -1.4539e-06),
    14: (-12.4239, 0.011531, -0.05609, 0.033293, -0.010755, 0.00233, -0.00034, 3.0721e-05, -1.223e-06),
    15: (0.9992, -0.071563, 0.036363, -0.01665, 0.004913, -0.00091, 0.000102, -6.3665e-06, 1.6979e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6296, None),  # 1
    (1.8602, 1.1311, 1.55),
    (-17.3456, 0.1499, None),
    (-12.1474, 0.2625, 1.67),
    (4.5215, 0.3382, None),  # 5
    (7.3979, 0.3736, 1.64),
    (-23.0569, 0.0708, None),
    (-4.7707, 0.3037, 1.55),
    (9.2239, 0.4998, None),
    (-9.6215, 0.6829, 1.55),  # 10
    (-4.968, 0.818, None),
    (-4.4124, 0.58, 1.64),
    (-3.6808, 0.03, None),
    (-6.5766, 0.6878, 1.54),
    (7.428, 0.3617, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5, None),  # 17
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
