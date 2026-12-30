"""Miniature camera lens, 8 elements, 9.37 mm, f/2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0471, 9.6103e-05, -4.732e-05, -0.00020266, 0.00039932, -0.00031263, 0.00013087, -3.1277e-05, 4.0422e-06, -2.2426e-07),
    3: (2.7422, -0.010239, 0.015477, -0.011688, 0.0048644, -0.00079199, -0.00011738, 6.889e-05, -1.029e-05, 5.2833e-07),
    4: (13.8781, -0.0090721, 0.019695, -0.015845, 0.0079049, -0.0022367, 0.00034345, -2.7461e-05, 1.6161e-06, -1.1175e-07),
    5: (2.0438, -0.0020632, 0.012868, -0.013535, 0.012134, -0.007333, 0.0030296, -0.00077998, 0.00010973, -6.2663e-06),
    6: (17.1092, -0.0113, 0.0052018, -0.0024763, 0.002478, -0.0013581, 0.00053858, -0.00012457, 1.2587e-05, -1.906e-07),
    7: (17.8435, -0.0088119, -0.00068544, 0.0091122, -0.012724, 0.011097, -0.0058345, 0.001841, -0.00032114, 2.3933e-05),
    8: (50.0, -0.015046, -0.0099608, 0.0095103, -0.0093695, 0.0066731, -0.003008, 0.00082509, -0.00012617, 8.1304e-06),
    9: (-47.8833, -0.024144, 0.0075639, -0.010057, 0.0058564, -0.0029812, 0.0014922, -0.00050246, 8.8843e-05, -6.3488e-06),
    10: (-64.1128, -0.036693, 0.018635, -0.011725, 0.0042998, -0.0017409, 0.00096646, -0.0003575, 6.4999e-05, -4.5577e-06),
    11: (50.0, -0.033434, 0.012968, -0.0080609, 0.0042363, -0.0018952, 0.00063092, -0.0001378, 1.6943e-05, -8.6626e-07),
    12: (-44.6178, -0.030698, -0.0033056, 0.0063605, -0.0039667, 0.0013339, -0.00026317, 3.035e-05, -1.9325e-06, 5.6372e-08),
    13: (50.0, -0.02834, -0.0031925, 0.0058107, -0.0029548, 0.00085344, -0.00014501, 1.4394e-05, -7.7696e-07, 1.7699e-08),
    14: (1.4363, -0.0033961, -0.01432, 0.0045617, -0.00091938, 0.00012595, -1.0974e-05, 5.786e-07, -1.7005e-08, 2.167e-10),
    15: (23.7402, 0.0126, -0.016214, 0.0047668, -0.00089448, 0.00011496, -9.6905e-06, 5.0221e-07, -1.4361e-08, 1.7196e-10),
    16: (-1.2183, -0.0082838, 0.0020027, -0.000165, 8.3793e-06, -3.0996e-07, 8.5305e-09, -1.6304e-10, 1.9756e-12, -1.2495e-14),
    17: (50.0, -0.019062, 0.0038956, -0.00052563, 4.7914e-05, -3.0365e-06, 1.3256e-07, -3.7807e-09, 6.2729e-11, -4.5417e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.1276, None),  # 1
    (2.7204, 1.1763, 1.55),
    (11.3006, 0.05, None),
    (13.7681, 0.3, 1.68),
    (5.4953, 0.2973, None),  # 5
    (9.2499, 0.4129, 1.55),
    (10.5108, 0.5312, None),
    (52.7564, 0.3, 1.57),
    (19.7772, 0.1008, None),
    (31.8482, 0.3981, 1.68),  # 10
    (60.6281, 0.7674, None),
    (26.0239, 0.3523, 1.57),
    (171.0992, 0.9168, None),
    (7.943, 0.4409, 1.55),
    (22.0942, 1.2897, None),  # 15
    (-3.8275, 0.26, 1.54),
    (-12506.8849, 0.5478, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9223, None),  # 19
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
