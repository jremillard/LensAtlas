"""Miniature camera lens, 8 elements, 3.87 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0229, -0.00094, 0.011763, -0.01752, -0.00142, 0.082919, -0.16444, 0.14877, -0.06528, 0.01106),
    2: (-92.0713, -0.00176, -0.03419, 0.17654, -0.37752, 0.46453, -0.33829, 0.14241, -0.03186, 0.002918),
    3: (-85.8704, -0.03899, 0.020639, -0.11509, 0.69169, -1.5734, 1.8814, -1.2158, 0.3978, -0.05161),
    4: (5.9921, -0.09216, 0.042927, 0.036645, -0.42574, 2.2788, -7.2929, 13.286, -12.613, 4.9079),
    5: (-99.0, -0.01765, -0.2797, 1.6017, -8.3204, 26.248, -52.322, 64.09, -43.9, 12.971),
    6: (28.3414, 0.073206, -0.50232, 2.011, -6.2323, 11.481, -12.982, 9.1012, -3.6223, 0.61903),
    7: (69.8169, -0.03043, 0.020176, -0.05072, -0.01107, 0.24718, -0.31954, 0.17375, -0.04428, 0.004363),
    8: (54.7227, -0.24144, 1.5356, -5.4869, 10.839, -12.543, 8.6662, -3.5047, 0.76368, -0.0691),
    9: (75.8683, -0.23795, 1.6331, -5.7273, 11.467, -14.88, 13.34, -8.3333, 3.2992, -0.61844),
    10: (95.8294, -0.09834, 0.22745, -0.43919, 0.50111, -0.28501, 0.058732, 0.011763, -0.00719, 0.000883),
    11: (-27.7136, -0.01337, -0.09461, 0.079643, -0.07129, 0.053509, -0.02401, 0.005335, -0.00042, 0.0),
    12: (11.3743, 0.045723, -0.09213, 0.034379, 0.000405, -0.00281, -0.00018, 0.000336, -5.1e-05, 0.0),
    13: (-99.0, 0.05819, -0.12056, 0.071947, -0.02406, 0.003068, 0.00069, -0.00026, 2.22e-05, 0.0),
    14: (-99.0, 0.043939, -0.08576, 0.050509, -0.01757, 0.003402, -0.00029, 1.77e-07, 9.68e-07, 0.0),
    15: (-18.3355, -0.10165, -0.00093, 0.02391, -0.01124, 0.002612, -0.00034, 2.35e-05, -6.8e-07, 0.0),
    16: (-0.7811, -0.20674, 0.096979, -0.03957, 0.01118, -0.00201, 0.000218, -1.3e-05, 3.19e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5106, 0.6244, 1.55),  # 1
    (6.256, 0.117, None),
    (5.1329, 0.2615, 1.67),
    (3.138, 0.2275, None),
    (78.2561, 0.3295, 1.55),  # 5
    (-5.8826, 0.0341, None),
    (-8.6217, 0.2, 1.65),
    (-8.198, 0.0332, None),
    (-9.6048, 0.2, 1.66),
    (33.0494, 0.2834, None),  # 10
    (8.0465, 0.3612, 1.67),
    (23.4844, 0.1341, None),
    (138.3482, 0.4896, 1.66),
    (8.2874, 0.0518, None),
    (2.6548, 0.6776, 1.54),  # 15
    (1.6684, 0.3134, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2917, None),  # 18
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
