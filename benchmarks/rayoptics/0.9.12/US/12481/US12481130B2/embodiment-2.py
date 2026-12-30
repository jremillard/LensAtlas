"""Miniature camera lens, 7 elements, 4.805 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.00059154, 0.0068057, -0.016688, 0.021107, -0.014116, 0.0048464, -0.00069232, 0.0, 0.0),
    2: (0.0, -0.10382, 0.25401, -0.38342, 0.3859, -0.2561, 0.10652, -0.025027, 0.0025196, 0.0),
    3: (0.0, -0.15536, 0.31151, -0.42831, 0.41583, -0.27718, 0.12093, -0.030818, 0.0034639, 0.0),
    4: (0.0, -0.07652, 0.1274, -0.10128, 0.0049266, 0.091328, -0.09524, 0.043273, -0.0073379, 0.0),
    5: (0.0, -0.039623, 0.0040987, 0.042908, -0.13588, 0.20544, -0.17796, 0.084899, -0.016786, 0.0),
    6: (0.0, -0.040363, -0.031864, 0.22184, -0.59523, 0.90854, -0.83436, 0.45268, -0.13108, 0.015328),
    7: (0.0, -0.05539, 0.086517, -0.30371, 0.63581, -0.86685, 0.75373, -0.40635, 0.12357, -0.016022),
    8: (0.0, -0.20711, 0.26492, -0.36363, 0.3049, -0.17332, 0.066895, -0.015351, 0.0013682, 6.3021e-05),
    9: (0.0, -0.3507, 0.4425, -0.43381, 0.25531, -0.079229, 0.0098569, 0.00080548, -0.00036277, 3.0828e-05),
    10: (0.0, -0.38042, 0.39123, -0.31738, 0.19458, -0.082886, 0.023579, -0.0042571, 0.00043877, -1.9557e-05),
    11: (-0.03456, -0.14006, 0.063158, -0.0095825, -0.019454, 0.016315, -0.0065941, 0.00149, -0.0001727, 7.7632e-06),
    12: (0.0, 0.10926, -0.10407, 0.065787, -0.029437, 0.0084705, -0.0014948, 0.00015567, -8.7536e-06, 2.0396e-07),
    13: (0.0, -0.099259, -0.0045583, 0.0185, -0.0054005, 0.00067018, -2.9734e-05, -1.3953e-06, 1.9041e-07, -5.424e-09),
    14: (-0.52244, -0.14494, 0.050498, -0.015275, 0.0033964, -0.00048683, 3.9362e-05, -1.3712e-06, -9.008e-09, 1.2737e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.975, 0.854, 1.545),  # 1
    (10.238, 0.057, None),
    (3.868, 0.24, 1.67),
    (2.36, 0.364, None),
    (8.075, 0.24, 1.67),  # 5
    (8.485, 0.245, None),
    (13.036, 0.649, 1.545),
    (11.05, 0.119, None),
    (9.294, 0.4, 1.5661),
    (4.413, 0.175, None),  # 10
    (2.541, 0.684, 1.545),
    (-6.324, 0.546, None),
    (-7.781, 0.39, 1.5346),
    (2.362, 0.204, None),
    (0.0, 0.21, 1.5163),  # 15
    (0.0, 0.503, None),  # 16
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
