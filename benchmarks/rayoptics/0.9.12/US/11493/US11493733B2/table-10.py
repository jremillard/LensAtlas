"""Miniature camera lens, 8 elements, 3.98 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1322, -0.01092, -0.00784, 0.012699, -0.0541, 0.091932, -0.09187, 0.053201, -0.01677, 0.00222),
    2: (-0.4801, -0.05183, -0.05816, 0.30661, -0.67571, 0.94109, -0.85468, 0.48374, -0.15422, 0.021113),
    4: (14.4859, -0.05058, -0.06578, 0.32029, -0.41949, 0.11315, 0.38762, -0.56996, 0.34019, -0.07822),
    5: (-7.583, 0.032861, -0.35512, 1.2838, -3.969, 9.4882, -15.623, 16.317, -9.6227, 2.4587),
    6: (-14.3832, 0.059851, -0.20879, 0.057695, 0.64382, -2.0802, 3.4853, -3.31, 1.746, -0.39661),
    7: (-3.0777, -0.01515, -0.03648, 0.019233, 0.18488, -1.319, 3.9546, -5.9488, 4.5622, -1.4093),
    8: (64.7649, -0.10229, 0.18133, -1.54, 6.3318, -16.556, 27.343, -27.731, 15.819, -3.8531),
    9: (76.0601, -0.15639, -0.06111, 0.30446, -1.8195, 5.5406, -9.6028, 9.7737, -5.4617, 1.3058),
    10: (-99.0, -0.22571, 0.17054, -0.69507, 1.1762, -0.48938, -1.5366, 2.8728, -2.0185, 0.51957),
    11: (20.3051, -0.19224, 0.27939, -0.6123, 0.73989, -0.24492, -0.60119, 0.84874, -0.44513, 0.087647),
    12: (99.0, -0.21283, 0.32197, -0.33395, 0.051483, 0.34519, -0.469, 0.22407, -0.01968, -0.00783),
    13: (-99.0, -0.19536, 0.046536, 0.28469, -0.77759, 1.0943, -0.92405, 0.45812, -0.1214, 0.013249),
    14: (36.1281, 0.002781, -0.20302, 0.31234, -0.3401, 0.26326, -0.14991, 0.057389, -0.01301, 0.001372),
    15: (-15.1731, -0.02921, 0.1014, -0.26353, 0.37361, -0.30339, 0.14496, -0.04032, 0.006047, -0.00038),
    16: (-1.2129, -0.24132, 0.15235, -0.07059, 0.045755, -0.02221, 0.006384, -0.00107, 9.97e-05, -4.1e-06),
    17: (-11.404, -0.15944, 0.12644, -0.07628, 0.033696, -0.01066, 0.002312, -0.00032, 2.63e-05, -9.4e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.868, 0.665, 1.55),  # 1
    (9.8855, 0.083, None),
    (0.0, 0.04, None),
    (9.2047, 0.235, 1.67),
    (3.5107, 0.0728, None),  # 5
    (3.0813, 0.2555, 1.67),
    (3.3647, 0.2086, None),
    (8.7744, 0.3325, 1.55),
    (-9.4934, 0.1259, None),
    (109.5718, 0.2633, 1.67),  # 10
    (11.0016, 0.1559, None),
    (-199.008, 0.2481, 1.67),
    (95.3126, 0.1493, None),
    (10.2656, 0.423, 1.55),
    (-1.9546, 0.3648, None),  # 15
    (-3.4032, 0.3241, 1.54),
    (1.7018, 0.2703, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5231, None),  # 19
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
