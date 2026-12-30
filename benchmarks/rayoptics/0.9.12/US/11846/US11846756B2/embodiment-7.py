"""Miniature camera lens, 6 elements, 3.79 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-20.2203, 0.43861, -1.3843, 3.3844, -6.7926, 9.315, -8.4576, 5.0863, -1.9258, 0.35769),
    2: (3.8686, -0.18382, -0.23998, -0.19251, 2.7374, -4.8959, 3.3553, -0.20774, -0.85223, 0.31562),
    3: (2.6457, -0.071435, -0.089155, -0.59361, 4.0035, -6.116, 2.3463, 2.7121, -3.0487, 0.88888),
    4: (37.2456, -0.36386, 0.5317, -0.28107, -0.89914, 3.719, -7.1188, 7.192, -3.6844, 0.76327),
    5: (-22.5611, -0.35343, 0.39325, -0.060346, -0.50004, 1.216, -1.7518, 1.3597, -0.39992, 0.0),
    6: (4.5546, -0.12255, 0.10238, -0.40207, 2.347, -6.4046, 9.5844, -7.5049, 2.4686, 0.0),
    7: (-100.0, -0.13144, 0.15073, -1.6238, 7.6618, -21.279, 35.527, -35.405, 19.406, -4.492),
    8: (99.0, -0.15914, -0.14439, 0.36794, -0.10715, -1.2714, 2.8404, -2.8224, 1.3976, -0.27684),
    9: (-7.2004, -0.017312, -0.32563, 0.26278, 0.27058, -0.99618, 1.1137, -0.63174, 0.18595, -0.022595),
    10: (76.5289, 0.071347, -0.44214, 0.5722, -0.377, 0.10854, 0.011524, -0.016827, 0.0042591, -0.00036544),
    11: (-0.015, -0.46304, 0.0079271, 0.76164, -0.8995, 0.51977, -0.17435, 0.034556, -0.0037654, 0.00017429),
    12: (-0.9607, -0.52552, 0.45763, -0.22362, 0.060273, -0.0070041, -0.00059069, 0.00029645, -3.5373e-05, 1.4827e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.692, 0.4239, 1.54),  # 1
    (3.5326, 0.05, None),
    (3.8648, 0.4575, 1.54),
    (7.4922, 0.03, None),
    (3.6972, 0.2761, 1.67),  # 5
    (3.3426, 0.4079, None),
    (65.0842, 0.3629, 1.54),
    (-200.0, 0.3413, None),
    (3.2844, 0.406, 1.56),
    (-17.9017, 0.443, None),  # 10
    (-4.473, 0.3, 1.54),
    (1.939, 0.0948, None),
    (0.0, 0.105, 1.52),
    (0.0, 0.5636, None),  # 14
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
