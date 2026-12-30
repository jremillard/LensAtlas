"""Miniature camera lens, 8 elements, 6.46 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-5.3719, 0.039024, -0.04178, 0.063813, -0.065175, 0.042529, -0.017601, 0.0044653, -0.00063319, 3.8393e-05),
    2: (12.289, 0.0027598, -0.0031099, -0.023311, 0.044611, -0.04076, 0.022035, -0.0071563, 0.0012902, -9.9271e-05),
    4: (42.253, 0.01051, -0.022535, -0.0059085, 0.035158, -0.036145, 0.020098, -0.0066387, 0.0012289, -9.8415e-05),
    5: (0.59459, 0.021575, -0.051343, 0.061963, -0.054915, 0.036393, -0.016318, 0.0044781, -0.00065784, 3.8734e-05),
    6: (-99.8, 0.0069863, -0.019682, -0.0032014, 0.014606, -0.011455, 0.0049263, -0.0013604, 0.0002344, -1.8175e-05),
    7: (13.635, 0.015377, -0.036765, 0.026389, -0.016911, 0.010379, -0.0046359, 0.0012592, -0.00018107, 1.0473e-05),
    8: (99.8, -0.0069269, 0.011327, -0.038005, 0.04248, -0.02724, 0.010925, -0.0026975, 0.00037411, -2.2198e-05),
    9: (37.851, 0.0013195, -0.035775, 0.038337, -0.025493, 0.011703, -0.0038382, 0.00085205, -0.00011213, 6.4722e-06),
    10: (35.204, 0.021848, -0.036453, 0.013345, 0.0086711, -0.0096712, 0.0038591, -0.00080564, 8.7971e-05, -3.993e-06),
    11: (7.204, 0.037748, -0.047928, 0.021521, -0.0018412, -0.0019462, 0.00083903, -0.00015215, 1.3393e-05, -4.626e-07),
    12: (-3.7736, -0.012487, 0.012352, -0.01562, 0.0083206, -0.0024496, 0.00040801, -3.7542e-05, 1.6447e-06, -1.75e-08),
    13: (-8.1489, -0.061518, 0.047345, -0.028299, 0.010983, -0.00272, 0.00042125, -3.9334e-05, 2.0277e-06, -4.45e-08),
    14: (-4.6879, -0.018864, 0.0021722, -0.001423, 0.00063931, -0.00018249, 3.3763e-05, -3.9573e-06, 2.616e-07, -7.3e-09),
    15: (-49.685, 0.025506, -0.018466, 0.0068475, -0.0016431, 0.00025518, -2.5553e-05, 1.5908e-06, -5.58e-08, 8e-10),
    16: (0.89102, -0.033825, 0.0017949, 0.0018603, -0.00054544, 7.4105e-05, -5.7534e-06, 2.614e-07, -6.5e-09, 1e-10),
    17: (-9.0745, -0.021777, 0.0030861, -9.8784e-05, -4.4285e-05, 8.1304e-06, -6.932e-07, 3.32e-08, -9e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.946, 0.868, 1.545),  # 1
    (11.558, 0.211, None),
    (0.0, -0.07, None),
    (12.431, 0.3, 1.671),
    (7.351, 0.355, None),  # 5
    (17.397, 0.35, 1.671),
    (11.396, 0.169, None),
    (21.521, 0.696, 1.545),
    (-13.974, 0.202, None),
    (-16.272, 0.4, 1.643),  # 10
    (-19.352, 0.342, None),
    (5.952, 0.41, 1.596),
    (3.589, 0.35, None),
    (2.975, 0.547, 1.545),
    (25.052, 0.923, None),  # 15
    (-10.359, 0.8, 1.545),
    (3.7162, 0.457, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.484, None),  # 19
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
