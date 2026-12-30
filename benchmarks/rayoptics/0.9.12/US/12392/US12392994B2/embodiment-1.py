"""Miniature camera lens, 7 elements, 6.518 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.79874, 9.1677e-05, 0.0043339, -0.0076576, 0.0084947, -0.005958, 0.0025935, -0.00068051, 9.59e-05, -5.6209e-06),
    2: (29.986, -0.019458, 0.012852, -0.0027663, -0.0030382, 0.0028648, -0.0011371, 0.00020807, -7.8756e-06, -1.6336e-06),
    3: (-10.511, -0.038379, 0.031581, -0.0091462, -0.0037555, 0.0057034, -0.0028869, 0.00079006, -0.00010631, 5.3409e-06),
    4: (-1.5527, -0.017891, 0.018435, 0.0074253, -0.027403, 0.031874, -0.021749, 0.0092277, -0.0022486, 0.00024552),
    5: (15.71, -0.027255, -0.020888, 0.014218, 0.0086725, -0.036884, 0.037264, -0.018954, 0.0049634, -0.00052554),
    6: (-5.4165, 0.031179, -0.12203, 0.14163, -0.10812, 0.054706, -0.018607, 0.0041348, -0.00053301, 2.9859e-05),
    7: (29.999, 0.074125, -0.16763, 0.1634, -0.09647, 0.036841, -0.0089493, 0.0013188, -0.00010589, 3.4486e-06),
    8: (10.117, 0.053533, -0.11172, 0.094006, -0.056223, 0.024081, -0.0068645, 0.0012138, -0.00011899, 4.8914e-06),
    9: (10.488, 0.033448, -0.040937, 0.026454, -0.012626, 0.003931, -0.00076488, 8.9981e-05, -5.876e-06, 1.6375e-07),
    10: (7.1979, -0.06399, 0.022736, -0.00045419, -0.0035081, 0.001454, -0.00027704, 2.8383e-05, -1.5176e-06, 3.3291e-08),
    11: (-1.8018, -0.0079506, -0.0065874, -0.00010379, 0.00014719, -3.8737e-05, 1.5835e-05, -2.771e-06, 2.035e-07, -5.3983e-09),
    12: (-4.5565, 0.07143, -0.035574, 0.0073111, -0.00081185, 4.254e-05, 9.9959e-07, -3.2487e-07, 2.0592e-08, -4.6002e-10),
    13: (-11.674, -0.061119, 0.017888, -0.0023088, 0.00015246, -3.586e-06, -1.7452e-07, 1.4934e-08, -3.9332e-10, 3.4015e-12),
    14: (-5.1117, -0.040606, 0.012496, -0.0027764, 0.00042232, -4.3605e-05, 3.0098e-06, -1.3211e-07, 3.3111e-09, -3.5886e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.739, 1.21, 1.5444),  # 1
    (16.187, 0.241, None),
    (5.741, 0.325, 1.67),
    (3.214, 0.38, None),
    (6.88, 0.733, 1.5444),  # 5
    (-12.29, 0.371, None),
    (-14.769, 0.401, 1.5661),
    (-41.041, 0.398, None),
    (8.32, 0.545, 1.5661),
    (8.372, 0.439, None),  # 10
    (3.018, 1.02, 1.5444),
    (3.567, 0.836, None),
    (3.386, 0.425, 1.5661),
    (1.933, 0.628, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.3, None),  # 16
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
