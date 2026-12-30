"""Miniature camera lens, 8 elements, 8.611 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.43  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.20824, -0.0008274, 0.00086227, -0.00011418, -3.5756e-05, 1.2146e-05, -1.029e-06, 0.0, 0.0, 0.0),
    2: (2.9029, -0.14886, 0.22001, -0.20695, 0.13133, -0.05625, 0.015883, -0.0028164, 0.00028328, -1.2309e-05),
    3: (-8.8246, -0.17301, 0.27712, -0.26832, 0.17271, -0.074214, 0.020977, -0.0037294, 0.00037695, -1.6485e-05),
    4: (-9.3976, -0.077464, 0.15975, -0.19291, 0.14479, -0.06922, 0.021376, -0.0041372, 0.00045598, -2.18e-05),
    5: (7.4693, 0.01526, 0.026025, -0.064081, 0.058131, -0.028758, 0.0086561, -0.0015999, 0.00016884, -7.8855e-06),
    6: (-18.217, 0.096086, -0.13113, 0.1068, -0.057006, 0.021447, -0.0059213, 0.0011651, -0.00014282, 7.8759e-06),
    7: (2.2846, 0.051342, -0.13419, 0.13446, -0.079512, 0.030295, -0.0077447, 0.0013438, -0.00014811, 7.8316e-06),
    8: (-4.6422, -0.0057845, -0.041648, 0.051691, -0.030598, 0.0099672, -0.0017114, 0.00012174, 0.0, 0.0),
    9: (99.0, -0.0061029, -0.022032, 0.012968, -0.0038477, 0.00039074, 0.0, 0.0, 0.0, 0.0),
    10: (89.578, 0.0040126, -0.025712, 0.013419, -0.0036497, 0.00050898, -5.4712e-05, 6.5795e-06, 0.0, 0.0),
    11: (-2.6528, 0.022959, -0.026448, 0.016311, -0.010723, 0.0049429, -0.0013344, 0.00018252, -9.4693e-06, 0.0),
    12: (-5.838, -0.011782, 0.0050229, -0.0024749, -0.0011071, 0.0011141, -0.00034307, 4.7064e-05, -2.422e-06, 0.0),
    13: (-16.655, -0.09159, 0.033042, -0.0088793, -0.00033301, 0.0010296, -0.00030582, 3.9041e-05, -1.8959e-06, 0.0),
    14: (-8.2036, -0.069784, 0.02525, -0.008066, 0.0017821, -0.00024029, 1.7732e-05, -5.7048e-07, 2.1909e-09, 0.0),
    15: (36.963, -0.023365, 0.0036967, -0.00050863, 0.00011599, -2.1766e-05, 2.6228e-06, -1.9773e-07, 8.439e-09, -1.526e-10),
    16: (0.21962, -0.024738, 0.0037367, -0.00060454, 8.7013e-05, -8.6871e-06, 5.0204e-07, -1.0631e-08, -3.9021e-10, 1.93e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.058, 1.117, 1.5444),  # 1
    (4.918, 0.1, None),
    (3.919, 0.34, 1.68),
    (4.539, 0.225, None),
    (10.284, 0.815, 1.5444),  # 5
    (-8.106, 0.152, None),
    (16.402, 0.34, 1.68),
    (4.013, 0.78, None),
    (20.26, 0.335, 1.68),
    (24.762, 0.561, None),  # 10
    (-6.368, 0.648, 1.68),
    (-4.978, 0.257, None),
    (5.768, 0.462, 1.5444),
    (4.284, 1.324, None),
    (-226.991, 0.409, 1.5444),  # 15
    (7.177, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.484, None),  # 18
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
