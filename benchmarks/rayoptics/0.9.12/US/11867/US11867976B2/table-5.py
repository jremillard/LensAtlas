"""Miniature camera lens, 9 elements, 5.98 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.2024, -0.001124, -0.0006259, 0.0005799, -0.0005787, 0.0001951, -1.454e-05, -8.482e-06),
    2: (0.0, -0.01802, 0.02223, -0.01432, 0.004934, -0.0007504, -4.123e-05, 1.54e-05),
    3: (-16.76, -0.02273, 0.02355, -0.01349, 0.004914, -0.0009355, 0.0001805, -3.055e-05),
    4: (-11.22, 0.02208, -0.01451, 0.01141, -0.005357, 0.00219, -0.0003521, 0.0001426),
    5: (0.0, -0.005414, -0.002275, 0.0007755, 0.0004953, 0.0001747, 0.0001281, -6.58e-06),
    6: (0.0, -0.00517, 0.000493, 0.0009139, 0.0004079, 0.0001671, 3.475e-05, -1.998e-05),
    7: (0.0, -0.01775, -0.01089, 0.0002962, -0.0001418, 0.0004126, 0.0001424, -1.401e-05),
    8: (0.0, -0.0113, -0.01182, -0.001195, 0.0002735, 0.0002007, 8.922e-05, -6.928e-05),
    9: (0.0, -0.01723, -0.002532, 0.001616, 0.0001314, 6.012e-05, 9.589e-08, -2.856e-05),
    10: (0.0, -0.03829, 0.0001639, 0.001458, 0.0004912, 5.082e-05, -4.442e-05, 4.233e-08),
    11: (0.0, -0.04801, -0.001172, -0.002328, 2.542e-05, 0.0003042, 3.364e-05, -1.927e-05),
    12: (0.0, -0.05494, 0.01056, -0.002338, -0.001316, 0.001129, -0.0002674, 2.131e-05),
    13: (0.6882, -0.008955, 0.02121, -0.01222, 0.004151, -0.000682, 2.905e-05, 2.341e-06),
    14: (-2.167, -0.01624, 0.01587, -0.008514, 0.002354, -0.0003053, 1.678e-05, -5.022e-07),
    15: (0.0, -0.02183, 5.705e-05, -0.001222, 0.0002983, -5.775e-05, 5.619e-06, -2.678e-07),
    16: (0.0, -0.01442, -0.0002617, -0.0005101, 0.0001115, -8.229e-06, -3.029e-08, 2.531e-08),
    17: (0.0, -0.07061, 0.01158, -0.001763, 0.0001449, -8.45e-06, 3.143e-07, -5.433e-09),
    18: (-2.942, -0.04686, 0.0115, -0.002089, 0.0002372, -1.594e-05, 6.789e-07, -8.723e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.527, 0.853, 1.5443),  # 1
    (31.864, 0.055, None),
    (5.425, 0.29, 1.6707),
    (3.215, 0.188, None),
    (4.674, 0.298, 1.6707),  # 5
    (4.26, 0.362, None),
    (24.516, 0.3, 1.5443),
    (15.919, 0.045, None),
    (21.716, 0.429, 1.5443),
    (-15.714, 0.45, None),  # 10
    (-29.243, 0.404, 1.5443),
    (-7.067, 0.104, None),
    (-2.973, 0.255, 1.6707),
    (-3.217, 0.03, None),
    (6.291, 0.465, 1.5443),  # 15
    (5.494, 0.434, None),
    (10.96, 1.257, 1.5443),
    (2.751, 0.25, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.579, None),  # 20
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
