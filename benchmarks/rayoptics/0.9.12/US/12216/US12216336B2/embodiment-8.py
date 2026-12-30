"""Miniature camera lens, 9 elements, 3.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.032887, -0.0081057, 0.0019689, -0.00032808, 3.4993e-05, -2.0727e-06, 5.0988e-08),
    2: (0.0, 0.0068298, -0.0033551, 0.0011653, -0.00028075, 3.6527e-05, -2.3741e-06, 6.1124e-08),
    3: (0.0, -0.04936, 0.013194, -0.0047723, 0.0065624, -0.0058427, 0.0018376, -0.00019798),
    4: (0.0, 0.0027494, 0.077009, -0.14637, 0.28106, -0.27727, 0.14631, -0.031197),
    5: (0.0, 0.014534, 0.019423, -0.032832, 0.061371, -0.06472, 0.037486, -0.010001),
    6: (0.0, 0.014074, -0.015906, 0.074009, -0.1365, 0.14196, -0.073988, 0.014677),
    7: (0.0, -0.0015716, -0.0044849, -0.0018253, 0.0053154, -0.0073188, 0.0042884, -0.00080774),
    8: (0.0, -0.046319, -0.02772, 0.042824, -0.049429, 0.034033, -0.013065, 0.0021709),
    9: (0.0, -0.01979, -0.077005, 0.04717, -0.013435, 0.00048381, 0.0011691, -0.00025914),
    10: (0.0, -0.033352, -0.034336, 0.023818, -0.0052905, -0.00031841, 0.0003918, -5.5936e-05),
    11: (0.0, -0.10035, 0.070656, -0.033903, 0.01061, -0.0020972, 0.00023964, -1.2304e-05),
    12: (0.0, -0.14302, 0.050063, -0.0061931, -0.0032512, 0.001722, -0.0003102, 1.9953e-05),
    13: (-1.2805, -0.046614, -0.0081749, 0.0085273, -0.0034739, 0.00076493, -8.5132e-05, 3.7224e-06),
    14: (0.0, 0.040815, -0.03597, 0.013428, -0.0026025, 0.00026488, -1.2356e-05, 1.3832e-07),
    15: (-0.7285, -0.14409, 0.006119, 0.0097907, -0.0029294, 0.00035931, -1.9273e-05, 3.0664e-07),
    16: (-0.9797, -0.17013, 0.049421, -0.0080638, 0.00075338, -3.852e-05, 9.4063e-07, -7.0943e-09),
    17: (-1.1955, -0.051692, 0.029245, -0.0064243, 0.00073772, -4.6104e-05, 1.4778e-06, -1.8922e-08),
    18: (0.0, -0.036142, 0.0093089, -0.0014039, 0.00012331, -6.3806e-06, 1.8174e-07, -2.2084e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-166.8592, 0.7278, 1.57),  # 1
    (4.7771, 0.3587, None),
    (1.9666, 0.2924, 1.67),
    (1.842, 0.6882, None),
    (7.7556, 0.3331, 1.54),  # 5
    (65.8541, 0.2818, None),
    (14.5364, 0.7377, 1.54),
    (-3.7951, 0.4185, None),
    (72.4442, 0.2506, 1.67),
    (11.6078, 0.0692, None),  # 10
    (5.0141, 0.6453, 1.54),
    (5.6841, 0.3103, None),
    (2.403, 0.8712, 1.54),
    (-5.607, 0.4576, None),
    (2.7092, 0.25, 1.67),  # 15
    (2.3578, 0.4259, None),
    (-3.6248, 0.25, 1.67),
    (6.4566, 0.1816, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.54, None),  # 20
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
