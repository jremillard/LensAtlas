"""Miniature camera lens, 7 elements, 3.92 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (25.1133, -0.0036392, 0.005195, 0.00047325, -0.00064256, -0.00024419, 0.00010832, -2.5728e-05, -2.9503e-06, 7.661e-08),
    2: (20.3713, 0.0096232, 0.0052081, 0.0020816, 0.00034628, -0.00065692, -0.0002048, 2.4589e-05, 8.0134e-08, -3.07e-07),
    3: (-1.2347, 0.024549, 0.023889, -0.072442, 0.11397, -0.10088, 0.046033, -0.0086866, 0.0, 0.0),
    4: (-21.3432, -0.088411, 0.025235, 0.02468, -0.05964, 0.049409, -0.017482, 0.0017391, 0.0, 0.0),
    5: (-24.3207, 0.0094505, -0.18066, 0.2933, -0.17284, -0.022519, 0.083945, -0.030374, 0.0, 0.0),
    6: (-8.2335, -0.0096145, -0.0062935, -0.0046611, 0.17531, -0.28955, 0.19864, -0.046669, 0.0, 0.0),
    7: (99.0, -0.046536, 0.029916, -0.15089, 0.21143, -0.14341, -0.00051781, 0.026741, 0.0, 0.0),
    8: (5.2452, -0.062656, 0.045185, -0.16949, 0.21339, -0.17668, 0.08785, -0.018544, 0.0, 0.0),
    9: (-4.7993, -0.086219, 0.074854, -0.22713, 0.25267, -0.085941, -0.00010534, 0.0021265, 0.0, 0.0),
    10: (-2.0405, -0.23098, 0.2144, -0.19434, 0.11898, -0.0042139, -0.021037, 0.0051883, 0.0, 0.0),
    11: (-3.5502, -0.094741, 0.091845, -0.15391, 0.12456, -0.056962, 0.013468, -0.0012421, 0.0, 0.0),
    12: (-24.3027, 0.17378, -0.21136, 0.11777, -0.040945, 0.008603, -0.00096678, 4.391e-05, 0.0, 0.0),
    13: (-1.7336, -0.36835, 0.16901, -0.046267, 0.0093161, -0.0013262, 0.00011277, -4.1482e-06, 0.0, 0.0),
    14: (-4.0248, -0.1875, 0.097385, -0.037184, 0.009292, -0.0013756, 0.00010818, -3.4371e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.0652, 0.3, 1.65),  # 1
    (6.4674, 0.0417, None),
    (1.9305, 0.7138, 1.55),
    (5.8068, 0.1466, None),
    (2.5743, 0.23, 1.67),  # 5
    (2.2697, 0.3013, None),
    (11.6976, 0.5606, 1.55),
    (-6.3832, 0.2633, None),
    (-1.7887, 0.2378, 1.67),
    (-4.0016, 0.0499, None),  # 10
    (1.7028, 0.4964, 1.55),
    (5.6676, 0.4355, None),
    (1.9534, 0.4217, 1.55),
    (1.1242, 0.5991, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.2723, None),  # 16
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
