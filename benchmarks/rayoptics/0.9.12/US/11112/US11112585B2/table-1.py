"""Miniature camera lens, 6 elements, 4.06 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0659, -0.008702, 0.044192, -0.13489, 0.2514, -0.30986, 0.24767, -0.12425, 0.035285, -0.0043435),
    2: (-99.0, -0.082259, 0.47163, -1.3543, 2.5475, -3.2559, 2.7741, -1.5029, 0.46683, -0.063194),
    4: (-0.043, -0.19362, 0.71298, -1.8224, 3.3934, -4.3845, 3.8205, -2.1272, 0.68225, -0.095745),
    5: (-0.4327, -0.12362, 0.22567, 0.19805, -2.506, 7.7675, -12.952, 12.499, -6.5613, 1.4565),
    6: (-99.0, -0.084184, 0.12175, -0.6113, 1.5503, -2.4294, 2.0559, -0.66541, -0.18866, 0.13951),
    7: (6.4447, -0.14918, 0.016592, 0.20867, -0.74065, 1.0917, -0.93678, 0.48594, -0.13563, 0.013819),
    8: (-30.1263, -0.23726, 0.15269, -0.17304, 0.40197, -0.82364, 0.88057, -0.48428, 0.13398, -0.015477),
    9: (-47.2874, -0.18006, 0.04876, 0.029053, 0.0057143, -0.10489, 0.11709, -0.055693, 0.012814, -0.0012067),
    10: (99.0, -0.028364, -0.052148, -0.01746, 0.10235, -0.10326, 0.048986, -0.011788, 0.0013556, -5.8329e-05),
    11: (-7.941, -0.11066, 0.1634, -0.24597, 0.2243, -0.11458, 0.034559, -0.0062157, 0.00062367, -2.7167e-05),
    12: (-2.4362, -0.12883, 0.027898, 0.0027316, 0.0089221, -0.0072077, 0.0022121, -0.00034822, 2.8272e-05, -9.4439e-07),
    13: (-11.4393, -0.12299, 0.079771, -0.045396, 0.020197, -0.0065858, 0.0014698, -0.00020979, 1.7094e-05, -5.9836e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7272, 0.8616, 1.55),  # 1
    (-300.0, 0.1715, None),
    (0.0, -0.1316, None),
    (4.3, 0.2, 1.67),
    (2.0031, 0.3821, None),  # 5
    (27.6682, 0.4883, 1.55),
    (81.6135, 0.1426, None),
    (10.634, 0.3, 1.67),
    (10.2058, 0.2642, None),
    (46.6403, 0.6329, 1.55),  # 10
    (-1.4594, 0.3314, None),
    (-3.1532, 0.3376, 1.54),
    (1.8205, 0.2765, None),
    (0.0, 0.1101, 1.52),
    (0.0, 0.583, None),  # 15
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
