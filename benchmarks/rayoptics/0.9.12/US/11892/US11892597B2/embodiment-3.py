"""Miniature camera lens, 9 elements, 3.285 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.20505, 0.014835, -0.002205, 0.13403, -0.3808, 0.48487, 0.162, -1.0587, 1.0592, -0.34873),
    2: (-42.537, -0.43506, 4.0139, -19.321, 63.565, -144.65, 223.29, -221.82, 127.48, -32.125),
    3: (-21.346, -0.36802, 3.3418, -16.33, 53.312, -120.68, 185.99, -185.21, 106.95, -27.137),
    4: (-9.4724, 0.089861, 0.071815, -0.18122, -0.98998, 5.3103, -11.15, 12.559, -7.512, 1.882),
    5: (-36.747, 0.037921, -0.12158, 0.082609, 0.11239, -1.0787, 2.9787, -3.692, 2.265, -0.57251),
    6: (32.617, -0.14362, 0.15499, -0.52403, 2.5499, -8.3058, 16.531, -18.575, 10.904, -2.6151),
    7: (99.0, -0.11961, 0.11977, -0.13478, 0.64025, -2.9579, 7.3028, -9.0761, 5.4651, -1.2797),
    8: (99.0, -0.086885, -0.027812, 0.046585, -0.29227, 0.59845, -0.71249, 0.72334, -0.54551, 0.1783),
    9: (99.0, -0.14643, 0.05308, -0.55466, 1.747, -3.4558, 4.4187, -3.3497, 1.3516, -0.22244),
    10: (13.27, -0.1456, 0.080336, -0.59535, 1.1461, -0.80952, -0.14797, 0.57742, -0.33236, 0.064777),
    11: (0.30332, 0.0071585, 0.031974, 0.17034, -1.4409, 3.7893, -4.8512, 3.2752, -1.1197, 0.15313),
    12: (-8.8171, -0.26657, 1.0055, -2.1195, 2.2798, -0.85508, -0.61326, 0.81762, -0.34363, 0.052901),
    13: (-99.0, -0.15002, 1.0727, -2.9873, 4.6373, -4.636, 3.0616, -1.2829, 0.30769, -0.032188),
    14: (99.0, -0.056151, 0.069636, -0.062111, -0.076026, 0.26644, -0.32272, 0.20071, -0.06235, 0.0076128),
    15: (-10.333, 0.065359, -0.37917, 0.55714, -0.74278, 0.83208, -0.64297, 0.30451, -0.080165, 0.0090649),
    16: (-54.887, 0.21838, -0.47423, 0.43036, -0.25228, 0.1078, -0.035227, 0.0082581, -0.0011664, 7.1202e-05),
    17: (39.971, -0.38104, 0.063365, 0.23206, -0.25985, 0.13893, -0.042495, 0.0075418, -0.0007236, 2.9088e-05),
    18: (-3.6572, -0.33784, 0.27817, -0.14212, 0.050644, -0.013147, 0.0024496, -0.00030697, 2.2758e-05, -7.4305e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.099, 0.303, 1.5584),  # 1
    (3.614, 0.017, None),
    (2.097, 0.2, 1.6165),
    (1.611, 0.177, None),
    (3.377, 0.359, 1.5584),  # 5
    (-6.534, 0.058, None),
    (-11.631, 0.186, 1.575),
    (-11.983, 0.385, None),
    (-27.335, 0.419, 1.5474),
    (-5.294, 0.22, None),  # 10
    (-1.904, 0.09, 1.7283),
    (-4.802, 0.015, None),
    (-138.731, 0.287, 1.6165),
    (-16.28, 0.045, None),
    (1.716, 0.615, 1.5644),  # 15
    (15.411, 0.46, None),
    (16.033, 0.2, 1.5584),
    (1.237, 0.147, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.206, None),  # 20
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
