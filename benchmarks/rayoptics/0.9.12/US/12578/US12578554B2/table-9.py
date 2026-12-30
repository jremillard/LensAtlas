"""Miniature camera lens, 6 elements, 5.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (0.0529, -0.0031547, 0.045705, -0.27368, 1.0784, -2.8641, 5.2767, -6.8884, 6.4507, -4.3453, 2.0878, -0.69869, 0.15498, -0.020531, 0.0012338),
    2: (7.912, -0.026534, -0.12995, 1.2163, -6.407, 22.171, -52.781, 88.894, -107.5, 93.649, -58.223, 25.186, -7.1979, 1.2211, -0.093069),
    3: (0.0, -0.051195, 0.15435, -1.1816, 6.7944, -25.107, 62.995, -111.02, 139.83, -126.43, 81.391, -36.397, 10.743, -1.8818, 0.14812),
    4: (1.9697, -0.020286, 0.10914, -0.81668, 5.3574, -23.851, 74.733, -168.31, 274.74, -324.61, 274.27, -161.29, 62.627, -14.42, 1.4901),
    5: (0.0, -0.06669, 0.33023, -2.4563, 11.763, -38.465, 88.419, -145.88, 174.53, -151.43, 94.165, -40.831, 11.698, -1.9856, 0.1508),
    6: (0.0, -0.090866, 0.22545, -0.98762, 3.2429, -7.8504, 13.941, -18.243, 17.577, -12.371, 6.2524, -2.199, 0.50859, -0.069202, 0.0041761),
    7: (-98.1121, -0.14484, 0.22278, -0.72517, 2.0538, -4.3417, 6.7075, -7.6188, 6.3941, -3.9565, 1.7826, -0.56853, 0.1215, -0.015584, 0.00090522),
    8: (0.0638, -0.13474, 0.1276, -0.20957, 0.32208, -0.38631, 0.34274, -0.22112, 0.10275, -0.033902, 0.0077622, -0.0011865, 0.00011294, -5.8106e-06, 1.1167e-07),
    9: (0.6925, -0.057121, 0.031742, -0.019489, -0.00065133, 0.017697, -0.020153, 0.012663, -0.0051851, 0.0014463, -0.00027651, 3.5617e-05, -2.9522e-06, 1.4215e-07, -3.0222e-09),
    10: (0.1519, -0.037363, 0.029525, -0.011651, 0.0010231, 0.002598, -0.0016711, 0.00048433, -8.5001e-05, 1.2836e-05, -2.3096e-06, 3.738e-07, -3.8998e-08, 2.224e-09, -5.3004e-11),
    11: (6.2249, -0.18847, 0.082177, -0.018614, -3.3866e-05, 0.0017855, -0.00071945, 0.00016251, -2.43e-05, 2.5214e-06, -1.8325e-07, 9.1811e-09, -3.0277e-10, 5.9248e-12, -5.2185e-14),
    12: (-1.012, -0.18132, 0.099294, -0.045193, 0.015977, -0.0042579, 0.0008455, -0.00012471, 1.3625e-05, -1.0945e-06, 6.3633e-08, -2.5993e-09, 7.0638e-11, -1.1453e-12, 8.3766e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.083, 0.8384, 1.54),  # 1
    (7.3901, 0.1027, None),
    (13.165, 0.252, 1.67),
    (6.0006, 0.4694, None),
    (39.8764, 0.396, 1.54),  # 5
    (34.8137, 0.2411, None),
    (119.0344, 0.4901, 1.62),
    (10.5807, 0.4546, None),
    (6.5778, 0.6938, 1.54),
    (-3.9146, 0.7021, None),  # 10
    (19.689, 0.7264, 1.54),
    (1.8845, 0.3616, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6417, None),  # 14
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
