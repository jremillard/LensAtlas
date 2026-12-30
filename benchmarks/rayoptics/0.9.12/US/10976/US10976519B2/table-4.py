"""Miniature camera lens, 7 elements, 3.66 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-15.5795, 0.21568, -0.37435, 0.5062, -0.58492, 0.44124, -0.20124, 0.053894, -0.0078284, 0.0004772),
    2: (-17.6658, 0.089671, -0.32814, 0.30544, -0.28957, 0.3451, -0.25526, 0.10037, -0.019845, 0.0015632),
    3: (-15.8172, -0.00080009, 0.13832, -0.84595, 1.3843, -1.0284, 0.39086, -0.077419, 0.0085688, -0.00067175),
    4: (89.2223, -0.046929, 0.052336, -0.35508, 0.76162, -0.80751, 0.47557, -0.1578, 0.027611, -0.0019835),
    5: (43.7944, -0.069491, 0.31235, -1.2014, 2.4058, -2.8517, 2.0061, -0.78854, 0.15064, -0.009383),
    6: (-15.5574, 0.096408, -0.2238, 0.85846, -2.2568, 3.5543, -3.409, 1.9512, -0.60568, 0.077908),
    7: (-99.0, -0.091085, 0.19923, -0.53698, 1.0069, -1.1522, 0.79348, -0.32093, 0.070083, -0.0063682),
    8: (5.5905, -0.14244, 0.20372, -0.58597, 1.0026, -1.0079, 0.61492, -0.22208, 0.043608, -0.0035907),
    9: (-28.1862, 0.0093661, 0.18729, -0.59447, 0.82254, -0.71947, 0.40353, -0.13977, 0.027138, -0.0022486),
    10: (-99.0, 0.071234, -0.10899, 0.10225, -0.10325, 0.062549, -0.020974, 0.0039117, -0.000382, 1.527e-05),
    11: (-70.6702, 0.23774, -0.51589, 0.48805, -0.30329, 0.11584, -0.024696, 0.0024724, -4.0084e-05, -6.8407e-06),
    12: (-99.0, 0.1638, -0.28938, 0.21152, -0.098367, 0.029996, -0.0058052, 0.00067861, -4.346e-05, 1.1665e-06),
    13: (-8.409, -0.25402, 0.13844, -0.05241, 0.015891, -0.0035018, 0.00051148, -4.6234e-05, 2.3309e-06, -4.9973e-08),
    14: (-4.6539, -0.16977, 0.10073, -0.041395, 0.011391, -0.0020721, 0.00024251, -1.7434e-05, 6.9687e-07, -1.1803e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8211, 0.3753, 1.55),  # 1
    (1.8803, 0.1229, None),
    (2.0406, 0.524, 1.55),
    (-14.2081, 0.069, None),
    (9.0264, 0.26, 1.67),  # 5
    (2.9562, 0.325, None),
    (8.5528, 0.3548, 1.65),
    (8.6701, 0.2675, None),
    (4.4619, 0.3549, 1.55),
    (15.7593, 0.2, None),  # 10
    (5.9681, 0.3909, 1.65),
    (3.4692, 0.1, None),
    (1.2678, 0.5257, 1.55),
    (1.0607, 0.2622, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.6378, None),  # 16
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
