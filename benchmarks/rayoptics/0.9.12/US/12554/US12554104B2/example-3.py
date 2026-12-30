"""Wide-angle lens, 8 elements, 5.85 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-4.9785, 0.031821, -0.0134, 0.011512, -0.0070405, 0.0020987, 7.2353e-05, -0.00025236, 6.8486e-05, -6.2197e-06),
    3: (8.9597, 0.0055758, -0.017386, 0.0083632, -0.0022458, 0.0024804, -0.0024756, 0.0011392, -0.00024829, 2.1097e-05),
    4: (40.995, 0.013922, -0.033154, 0.018912, -0.0011022, -0.0028501, 0.0010249, -1.8929e-05, -4.3058e-05, 5.3885e-06),
    5: (2.4332, 0.016466, -0.030826, 0.025165, -0.012389, 0.0042455, -0.00095558, 3.9646e-05, 4.4533e-05, -8.0411e-06),
    6: (-163.71, 0.0061681, -0.026714, 0.014006, -0.0067881, 0.0038341, -0.0019245, 0.00053956, -5.9681e-05, 8.426e-07),
    7: (20.047, 0.013708, -0.03016, 0.020974, -0.014274, 0.0094373, -0.0043424, 0.0011884, -0.00017, 9.6982e-06),
    8: (85.424, -0.0056107, 0.012966, -0.034597, 0.03422, -0.020162, 0.0076914, -0.0018606, 0.00025693, -1.5233e-05),
    9: (41.279, -0.00045861, -0.039808, 0.045865, -0.032623, 0.015461, -0.0049501, 0.0010294, -0.00012524, 6.7044e-06),
    10: (11.02, 0.025035, -0.049037, 0.034531, -0.0094307, -0.00072127, 0.0011857, -0.00032647, 4.0346e-05, -1.9681e-06),
    11: (64.49, 0.031601, -0.04191, 0.021084, -0.0041396, -0.00045275, 0.00039497, -8.0561e-05, 7.3734e-06, -2.583e-07),
    12: (-5.7032, -0.024535, 0.026292, -0.023313, 0.010772, -0.0029718, 0.00048484, -4.5279e-05, 2.0837e-06, -3.09e-08),
    13: (-10.862, -0.068016, 0.054069, -0.030018, 0.010709, -0.0024775, 0.00036391, -3.2497e-05, 1.6065e-06, -3.38e-08),
    14: (-5.261, -0.019088, 0.0012865, -0.00062826, 0.00028675, -6.7025e-05, 8.9921e-06, -8.334e-07, 5.26e-08, -1.5e-09),
    15: (58.111, 0.02991, -0.021195, 0.0072943, -0.0015403, 0.0002077, -1.8186e-05, 1.0062e-06, -3.2e-08, 4e-10),
    16: (0.81729, -0.037129, 0.0051537, 0.00041606, -0.00021319, 2.9227e-05, -2.0793e-06, 8.2e-08, -1.7e-09, 0.0),
    17: (-11.345, -0.022101, 0.0037439, -0.00026304, -2.5956e-05, 7.3223e-06, -7.216e-07, 3.78e-08, -1e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.457, None),  # 1
    (2.803, 0.797, 1.545),
    (10.83, 0.096, None),
    (12.494, 0.293, 1.671),
    (7.196, 0.346, None),  # 5
    (20.346, 0.346, 1.671),
    (11.667, 0.119, None),
    (18.956, 0.672, 1.545),
    (-14.691, 0.048, None),
    (-18.83, 0.396, 1.643),  # 10
    (-25.762, 0.329, None),
    (5.372, 0.408, 1.588),
    (3.435, 0.361, None),
    (2.743, 0.641, 1.545),
    (55.063, 0.979, None),  # 15
    (-8.968, 0.55, 1.545),
    (3.311, 0.478, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.361, None),  # 19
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
