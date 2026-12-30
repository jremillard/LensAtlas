"""Miniature camera lens, 7 elements, 4.07 mm, f/1.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0705, -0.0036842, 0.0057195, -0.010058, 0.0084109, -0.0027979, -0.00070608, 0.00088576, -0.00026528, 2.6913e-05),
    2: (-100.0, 0.14386, -0.29858, 0.49152, -0.57788, 0.46413, -0.24699, 0.082799, -0.015754, 0.0012898),
    3: (7.6728, 0.14913, -0.39826, 0.68042, -0.81614, 0.65586, -0.3471, 0.11599, -0.022095, 0.0018192),
    4: (0.062, -0.02778, -0.039463, 0.086884, -0.095429, 0.029712, 0.037668, -0.048154, 0.021153, -0.0033028),
    5: (5.6682, 0.014072, -0.030075, 0.15924, -0.3089, 0.39319, -0.30668, 0.14144, -0.035739, 0.0039191),
    6: (-4.9891, -0.0010286, -0.025204, 0.14936, -0.38853, 0.68001, -0.7363, 0.48239, -0.17234, 0.025832),
    7: (-1.4324, -0.023639, -0.11676, 0.27562, -0.60956, 0.91299, -0.90525, 0.56383, -0.19804, 0.029657),
    8: (-100.0, -0.10998, -0.10719, 0.51554, -1.0563, 1.1591, -0.75526, 0.29792, -0.066744, 0.0065723),
    9: (-64.9719, 0.082029, -0.87173, 2.3182, -3.3841, 2.9386, -1.5613, 0.49999, -0.088928, 0.006761),
    10: (-43.6037, 0.046435, -0.47272, 0.8991, -0.93241, 0.57642, -0.21677, 0.04864, -0.0059987, 0.00031358),
    11: (-100.0, 0.093546, -0.17833, 0.098615, 0.011694, -0.048847, 0.028592, -0.0081851, 0.0012154, -7.497e-05),
    12: (-5.74, 0.089335, -0.054855, -0.070992, 0.11272, -0.067989, 0.022161, -0.0040972, 0.00040454, -1.6594e-05),
    13: (-27.4669, -0.067194, -0.099279, 0.093971, -0.034321, 0.006938, -0.00083626, 5.907e-05, -2.1983e-06, 3.1299e-08),
    14: (-0.562, -0.19585, 0.081356, -0.027681, 0.0071258, -0.0013366, 0.00016489, -1.1878e-05, 4.2096e-07, -4.7872e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.4747, 0.7349, 1.81),  # 1
    (-400.0, 0.04, None),
    (6.2646, 0.24, 1.67),
    (1.8255, 0.1854, None),
    (4.8538, 0.4412, 1.55),  # 5
    (26.4609, 0.4428, None),
    (-14.5323, 0.4502, 1.55),
    (53.579, 0.0884, None),
    (2.9193, 0.25, 1.67),
    (2.7963, 0.2246, None),  # 10
    (5.9712, 0.6506, 1.55),
    (-1.7565, 0.3137, None),
    (-3.7519, 0.3229, 1.54),
    (2.1238, 0.3797, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.4, None),  # 16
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
