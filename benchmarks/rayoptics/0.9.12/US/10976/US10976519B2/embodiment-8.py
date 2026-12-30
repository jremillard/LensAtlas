"""Miniature camera lens, 7 elements, 3.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-6.6689, 0.045013, -0.063688, 0.025611, -0.0041146, -0.00014721, 0.00014748, -2.0968e-05, 1.2757e-06, -2.9347e-08),
    3: (-7.031, 0.031166, -0.13499, 0.1077, -0.029, 6.3323e-05, 0.0014169, -0.00026845, 1.8649e-05, -3.7109e-07),
    4: (-6.2182, 0.054105, -0.057798, 0.0078886, 0.057855, -0.052007, 0.019624, -0.0037941, 0.00037069, -1.4544e-05),
    5: (12.6129, 0.056369, -0.15348, 0.14054, -0.083005, 0.03452, -0.0095868, 0.0016446, -0.0001558, 6.2024e-06),
    6: (93.2845, 0.022412, -0.097214, 0.081816, -0.03334, 0.0078482, -0.0011198, 9.5517e-05, -4.4805e-06, 8.8898e-08),
    7: (-11.5186, 0.025401, 0.01308, -0.052988, 0.20202, -0.39013, 0.42961, -0.26739, 0.087764, -0.011742),
    8: (-99.0, -0.031683, -0.038679, 0.034634, -0.040066, 0.02848, -0.010037, 0.0018306, -0.00016676, 5.9909e-06),
    9: (-96.7433, -0.098096, 0.13515, -0.27581, 0.30493, -0.23238, 0.1277, -0.047779, 0.010452, -0.00097345),
    10: (-99.0, -0.26091, 0.54905, -0.73398, 0.57201, -0.25985, 0.06881, -0.010418, 0.0008313, -2.6884e-05),
    11: (2.9143, -0.26742, 0.44775, -0.50673, 0.00036376, -0.15474, 0.039129, -0.0057895, 0.00046334, -1.5496e-05),
    12: (-61.3141, 0.31156, -0.45962, 0.36559, -0.25291, 0.14794, -0.061661, 0.015659, -0.002115, 0.00011577),
    13: (-86.6053, 0.38895, -0.51887, 0.33869, -0.13662, 0.03488, -0.0055882, 0.00054227, -2.9064e-05, 6.5952e-07),
    14: (-8.3102, -0.23808, 0.053927, 0.0075094, -0.0053115, 0.001049, -0.00010869, 6.3444e-06, -1.9704e-07, 2.533e-09),
    15: (-4.1437, -0.16234, 0.064894, -0.017276, 0.0029212, -0.00030158, 1.8922e-05, -7.0272e-07, 1.4169e-08, -1.1931e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2498, None),  # 1
    (1.8674, 0.24, 1.55),
    (1.7115, 0.1093, None),
    (1.9502, 0.6588, 1.55),
    (-14.785, 0.04, None),  # 5
    (13.2566, 0.24, 1.67),
    (3.3284, 0.4166, None),
    (5.8755, 0.325, 1.65),
    (5.7323, 0.2328, None),
    (-73.8517, 0.4881, 1.55),  # 10
    (-3.6749, 0.04, None),
    (4.158, 0.2693, 1.65),
    (6.7827, 0.4474, None),
    (1.3753, 0.3382, 1.55),
    (0.8612, 0.3302, None),  # 15
    (0.0, 0.2205, 1.52),
    (0.0, 0.6039, None),  # 17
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
