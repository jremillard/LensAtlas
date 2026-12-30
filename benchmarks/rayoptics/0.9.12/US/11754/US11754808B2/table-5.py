"""Miniature camera lens, 8 elements, 7.14 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.5374, 0.01285, -0.01657, 0.02785, -0.02679, 0.01611, -0.00591, 0.001241, -0.0001244, 2.895e-06),
    3: (0.0, 0.03377, -0.08007, 0.1485, -0.1701, 0.1274, -0.062, 0.01886, -0.003248, 0.0002403),
    4: (-1.167, 0.00564, -0.08636, 0.1655, -0.1931, 0.1471, -0.07271, 0.02246, -0.00393, 0.0002966),
    5: (-1.894, -0.01375, 0.01083, -0.04504, 0.0915, -0.1001, 0.06509, -0.02508, 0.005285, -0.0004676),
    6: (0.0, 0.02669, -0.03456, 0.08789, -0.1217, 0.1073, -0.06004, 0.02074, -0.00406, 0.0003484),
    7: (0.0, 0.003635, 0.01395, -0.02536, 0.0371, -0.03282, 0.01768, -0.005536, 0.0008839, -5.221e-05),
    8: (0.0, -0.06648, 0.08166, -0.164, 0.1938, -0.1474, 0.07105, -0.02083, 0.003345, -0.0002219),
    9: (0.0, -0.05834, -0.003658, 0.05825, -0.1111, 0.1085, -0.063, 0.02197, -0.004243, 0.000349),
    10: (0.0, -0.1619, 0.1741, -0.2071, 0.176, -0.102, 0.03901, -0.009345, 0.001288, -8.055e-05),
    11: (0.0, -0.1282, 0.112, -0.09316, 0.04877, -0.01549, 0.002704, -0.0001497, -2.206e-05, 2.846e-06),
    12: (0.0, 0.02164, 0.02583, -0.03271, 0.01738, -0.005879, 0.001308, -0.0001844, 1.477e-05, -5.034e-07),
    13: (0.0, -0.01232, 0.02129, -0.007383, 0.0003126, 0.0003787, -0.0001105, 1.447e-05, -9.52e-07, 2.543e-08),
    14: (-2.175, -0.02573, 0.00496, -0.005292, 0.002051, -0.0004222, 4.948e-05, -3.204e-06, 1.04e-07, -1.279e-09),
    15: (0.0, 0.01549, -0.01458, 0.002111, 9.099e-05, -8.366e-05, 1.326e-05, -1.006e-06, 3.833e-08, -5.778e-10),
    16: (0.3101, -0.1058, 0.03538, -0.007631, 0.001042, -8.978e-05, 4.886e-06, -1.636e-07, 3.086e-09, -2.488e-11),
    17: (-9.745, -0.05409, 0.01503, -0.003241, 0.0004807, -4.657e-05, 2.851e-06, -1.061e-07, 2.186e-09, -1.88e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.645, None),  # 1
    (2.768, 0.75, 1.5445),
    (13.985, 0.029, None),
    (3.601, 0.414, 1.6707),
    (2.41, 0.158, None),  # 5
    (7.088, 0.657, 1.5445),
    (53.306, 0.578, None),
    (-8.139, 0.421, 1.5445),
    (-14.189, 0.313, None),
    (-8.045, 0.329, 1.6707),  # 10
    (-25.021, 0.342, None),
    (-10.864, 0.609, 1.6142),
    (-9.349, 0.03, None),
    (2.565, 0.547, 1.5348),
    (4.886, 0.662, None),  # 15
    (6.761, 0.696, 1.5348),
    (2.53, 1.086, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.343, None),  # 19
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
