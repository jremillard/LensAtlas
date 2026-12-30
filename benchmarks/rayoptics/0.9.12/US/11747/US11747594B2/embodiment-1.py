"""Miniature camera lens, 7 elements, 7.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-0.4688, 0.009637, -0.00219, 0.005254, -0.0023952, 0.0, 0.0, 0.0, 0.0),
    3: (-30.0, -0.0125, 0.019682, -0.01631, 0.0059373, 0.0, 0.0, 0.0, 0.0),
    4: (16.7337, 0.019108, 0.006832, 0.013534, -0.067484, 0.1391, -0.13265, 0.062855, -0.011681),
    5: (-1.9547, 0.035701, -0.0243, 0.031741, -0.19076, 0.51607, -0.65821, 0.40993, -0.10298),
    6: (25.0, -0.04859, 0.095652, -0.54152, 0.63611, -0.33743, 0.065424, 0.0, 0.0),
    7: (25.0, -0.08541, 0.56207, -0.64177, -0.39893, 0.92531, -0.39151, 0.0, 0.0),
    8: (19.7923, -0.01072, 0.72777, -0.59408, -0.58071, 1.0834, -0.46878, 0.0, 0.0),
    9: (25.0, 0.028329, 0.21236, -0.4708, 0.65482, -0.38546, 0.064582, 0.0, 0.0),
    10: (24.9993, -0.061, -0.01237, -0.05039, -0.050609, 0.06099, -0.0117, 0.0, 0.0),
    11: (-3.5435, -0.01347, -0.00692, 0.022769, -0.12962, 0.17755, -0.11798, 0.040754, -0.0060466),
    12: (2.8539, 2.14e-05, -0.02999, 0.051822, -0.031066, 0.009817, -0.00179, 0.00017877, -7.5087e-06),
    13: (1.384, 0.097633, -0.17641, 0.12849, -0.048242, 0.010252, -0.00122, 7.1922e-05, -1.3128e-06),
    14: (-11.9843, 0.050985, -0.1204, 0.090341, -0.037257, 0.009213, -0.00135, 0.00010702, -3.5644e-06),
    15: (0.9992, -0.07108, 0.068259, -0.04028, 0.013878, -0.00296, 0.000388, -2.8532e-05, 8.9474e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6224, None),  # 1
    (1.7003, 1.135, 1.55),
    (-14.8737, 0.0901, None),
    (-9.4367, 0.26, 1.67),
    (6.359, 0.3231, None),  # 5
    (14.9761, 0.2461, 1.64),
    (-39.1618, 0.0651, None),
    (-5.3654, 0.3037, 1.55),
    (13.9488, 0.4326, None),
    (-6.7999, 0.32, 1.55),  # 10
    (-12.2705, 1.0688, None),
    (-4.4687, 0.58, 1.64),
    (-3.7088, 0.0664, None),
    (-3.0865, 0.389, 1.54),
    (-22.0882, 0.34, None),  # 15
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
