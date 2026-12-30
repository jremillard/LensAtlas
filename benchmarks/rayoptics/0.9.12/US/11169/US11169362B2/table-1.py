"""Miniature camera lens, 7 elements, 4.05 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7169, -0.039768, 0.0097233, -0.077534, 0.18204, -0.28031, 0.26401, -0.14489, 0.042765, -0.0052788),
    2: (-7.6189, 0.044667, -0.31302, 0.51259, -0.60762, 0.63228, -0.50532, 0.26453, -0.079137, 0.01021),
    3: (-1.3397, -0.089871, 0.033714, -0.15395, 0.54449, -0.82914, 0.77297, -0.45782, 0.15661, -0.023329),
    4: (-18.9177, -0.13255, 0.36741, -0.70919, 0.88183, -0.65104, 0.25869, -0.035765, -0.0045412, 8.5803e-05),
    5: (3.6615, -0.20432, 0.45307, -0.71546, 0.69863, -0.2497, -0.228, 0.3072, -0.13277, 0.019074),
    6: (-0.615, -0.073833, 0.096591, 0.19058, -0.86916, 1.5617, -1.4896, 0.69209, -0.064171, -0.038123),
    7: (-72.106, -0.086647, 0.20603, -0.96163, 2.9346, -6.0252, 8.0921, -6.7678, 3.1894, -0.64254),
    8: (-85.0589, -0.15042, 0.14002, -0.45287, 1.4133, -3.1544, 4.1317, -3.0715, 1.2106, -0.19661),
    9: (-8.3003, -0.22207, 0.2524, -0.73991, 2.1956, -4.227, 4.7152, -2.9898, 1.0021, -0.13792),
    10: (69.1787, -0.1598, -0.056877, 0.14361, 0.13976, -0.60705, 0.70922, -0.41097, 0.12079, -0.014331),
    11: (33.0857, 0.024497, -0.27461, 0.24998, -0.11097, 0.0072476, 0.0097471, -0.0020491, 0.0, 0.0),
    12: (-6.7598, 0.12629, -0.3043, 0.24206, -0.12242, 0.056033, -0.021116, 0.0051196, -0.00067247, 3.6261e-05),
    13: (-1.3025, -0.069117, -0.25198, 0.33066, -0.17764, 0.054432, -0.010305, 0.0012006, -7.9327e-05, 2.2828e-06),
    14: (-6.8068, -0.19203, 0.11414, -0.046772, 0.01492, -0.0039452, 0.00079812, -0.00010891, 8.6258e-06, -2.9394e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9372, 0.3388, 1.54),  # 1
    (1.5671, 0.0534, None),
    (1.4733, 0.7748, 1.55),
    (45.6099, 0.0319, None),
    (4.4792, 0.22, 1.67),  # 5
    (2.4621, 0.3172, None),
    (21.6723, 0.4359, 1.55),
    (18.9508, 0.1141, None),
    (12.6707, 0.312, 1.67),
    (12.4148, 0.2088, None),  # 10
    (12.2159, 0.5854, 1.55),
    (-1.7549, 0.3047, None),
    (-3.2031, 0.3, 1.54),
    (1.8178, 0.6128, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.1713, None),  # 16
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
