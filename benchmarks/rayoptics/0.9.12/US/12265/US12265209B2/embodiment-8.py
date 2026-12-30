"""Microscope built into a smartphone, 1x, embodiment 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.055  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-9.11, 0.415, -0.653, 1.06, -1.15, 0.789, -0.3, 0.047),
    4: (-31.6, 1.03, -2.24, 5.36, -10.8, 12.1, -6.73, 1.47),
    5: (-0.817, -1.08, 1.21, -2.26, -4.32, 6.56, 20.8, -26.8),
    6: (-3.79, 0.397, 0.454, -15.5, 27.0, 21.8, -39.5, -13.1),
    7: (1.64, 0.352, 0.565, -3.49, -18.7, 7.33, 54.0, 0.0),
    8: (-40.0, 0.777, 0.179, -0.855, 18.7, 16.7, -750.0, 1590.0),
    9: (0.0, 0.628, 0.347, 3.39, -0.731, 5.34e-07, 0.0, 0.0),
    10: (0.0, 0.564, 1.37, -7.81, 21.7, 8.19e-08, 0.0, 0.0),
    11: (-5.06, -0.0203, -1.35, -12.1, 117.0, -314.0, 199.0, 0.0),
    12: (-20.8, 0.57, -4.05, 4.61, 62.5, -91.9, -124.0, 0.0),
    13: (5.0, 0.364, -4.04, 13.9, 5.71, -87.8, 299.0, 0.0),
    14: (0.187, 0.00495, -0.907, 6.41, 1.75, -204.0, 635.0, 0.0),
    16: (-0.261, 0.00325, -0.000511, -0.0034, -0.00119, 0.00292, -0.00126, 0.0),
    17: (0.0, 0.0413, -0.0158, -0.00381, 0.0044, 0.000749, -0.0013, 0.0),
    18: (-13.4, -0.00952, -0.0184, 0.0212, -0.0029, -0.00317, 0.000417, 5.04e-07),
    19: (-3.68, 0.000858, 0.00171, 0.0251, -0.0248, 0.00875, 0.000316, -5.85e-08),
    20: (41.8, 0.0604, -0.0228, 0.0234, -0.0367, 0.028, -0.0107, -8.1e-06),
    21: (0.0, -0.0103, -0.0135, 0.0173, -0.00888, -0.0074, -8.86e-12, 6.14e-13),
    22: (0.0, -0.0973, -0.0289, 0.00396, 0.0391, -0.0146, 1.59e-11, 9.79e-13),
    23: (0.0, -0.0414, -0.0482, -0.00318, 0.043, -0.0193, 0.00557, 2.18e-06),
    24: (0.724, 0.225, -0.163, 0.0852, -0.0188, -0.00312, 0.00239, 0.0),
    25: (-1.8, -0.0113, 0.0141, -0.00716, -0.000279, 0.000471, 0.0, 0.0),
    26: (-13.2, -0.098, 0.0257, -0.0185, 0.00127, 0.000892, 0.0, 0.0),
    27: (-25.8, 0.053, -0.0413, 0.0039, 0.00142, -0.000273, 0.0, 0.0),
    28: (-3.71, -0.00262, 0.00149, 0.000123, 3.75e-05, -2.63e-06, -1.78e-06, 1.88e-07),
    29: (-18.2, -0.0321, 0.00514, -0.00079, -1.13e-05, 4.63e-06, 6.44e-07, -4.67e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, 1.52),  # 1
    (0.0, 0.25, None),
    (-0.97087, 0.615, 1.54),
    (-1.1468, 0.036, None),
    (0.57471, 0.15, 1.64),  # 5
    (0.40984, 0.174, None),
    (1.2469, 0.18, 1.54),
    (102.67, 0.093, None),
    (-2.4752, 0.137, 1.54),
    (-3.9526, 0.19, None),  # 10
    (-0.84034, 0.12, 1.64),
    (-1.5221, 0.018, None),
    (-23.866, 0.262, 1.54),
    (-0.84746, 0.225, None),
    (0.0, 0.166, None),  # 15
    (2.1186, 0.706, 1.53),
    (-8.4034, 0.045, None),
    (2.3256, 0.28, 1.64),
    (1.2706, 0.304, None),
    (11.494, 0.488, 1.53),  # 20
    (-14.771, 0.04, None),
    (7.1429, 0.3, 1.53),
    (279.33, 0.479, None),
    (-1.7241, 0.308, 1.64),
    (-2.451, 0.025, None),  # 25
    (3.2787, 0.603, 1.53),
    (-2.2779, 0.106, None),
    (-2.7701, 0.5, 1.53),
    (1.938, 0.2, None),
    (0.0, 0.3, 1.52),  # 30
    (0.0, 0.517, None),  # 31
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
