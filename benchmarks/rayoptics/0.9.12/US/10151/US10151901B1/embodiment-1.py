"""Miniature camera lens, 7 elements, 3.874 mm, f/2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.9762, -0.054303, 0.027695, -0.0083776, -0.038497, 0.041075, -0.011648, -0.0012306),
    2: (-4.5743, -0.017983, -0.011994, 0.0025494, -0.0050731, -0.01285, 0.011156, -0.00077925),
    3: (-2.2881, -0.052868, 0.022645, 0.0090644, -0.016596, -0.0013172, 0.0052599, -0.0016833),
    4: (0.0, -0.049767, 0.038652, -0.0089659, 0.018652, -0.0042804, -0.0090805, 0.0018924),
    5: (0.0, -0.037597, 0.021437, 0.0062047, -0.0028724, -0.0015115, 0.00046481, -0.00030227),
    6: (0.0, -0.053288, 0.0048968, -0.0081737, 0.0044732, 0.0010588, 0.00034608, -0.00033823),
    7: (0.0, -0.12145, 0.0093871, -0.0085841, 0.010844, -0.0010883, 0.00011769, -0.00034582),
    8: (0.0, -0.10028, 0.014217, -0.002911, 0.0018996, 0.001102, -0.00059001, -3.7861e-07),
    9: (5.964, -0.006418, 0.022407, -0.0049794, 0.0004265, -1.0068e-05, 3.9273e-05, -1.5503e-05),
    10: (-4.7161, -0.053814, 0.034261, -0.0033424, -0.00040968, -5.981e-06, 2.0109e-05, -2.0365e-06),
    11: (0.0, -0.0192, 0.0015, -0.00014438, -3.1403e-05, -2.2202e-05, 1.3774e-05, -1.5472e-06),
    12: (-17.7, -0.0036037, -0.0030345, 0.00015115, 1.1278e-05, -7.3261e-06, 3.8923e-07, 1.6433e-08),
    13: (-8.3552, -0.024869, 0.00019648, 0.00027342, -4.6767e-06, -1.0864e-06, -3.4403e-07, 3.0368e-08),
    14: (-4.77, -0.034644, 0.0048158, -0.00028197, 6.3579e-06, 9.9924e-07, -1.6583e-07, -6.9356e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.927, 0.24, 1.6509),  # 1
    (1.376, 0.105, None),
    (2.194, 0.445, 1.5352),
    (49.36, 0.065, None),
    (5.653, 0.447, 1.5352),  # 5
    (123.737, 0.55, None),
    (7.435, 0.338, 1.6613),
    (5.618, 0.715, None),
    (-4.483, 0.55, 1.755),
    (-1.144, 0.03, None),  # 10
    (15.35, 0.421, 1.713),
    (2.278, 0.035, None),
    (1.851, 0.26, 1.6509),
    (0.961, 0.631, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.5, None),  # 16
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
