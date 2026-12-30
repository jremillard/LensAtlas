"""Miniature camera lens, 7 elements, 3.75 mm, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1598, -0.0009775, 0.040207, -0.16732, 0.40534, -0.62409, 0.59325, -0.337, 0.097385, -0.010367),
    2: (-31.7033, -0.051596, -0.052802, 0.14964, -0.10663, -0.11388, 0.29461, -0.27885, 0.13525, -0.027625),
    4: (-24.6095, -0.099317, 0.0066921, -0.022974, 1.0298, -2.9027, 3.9373, -2.9243, 1.1447, -0.18395),
    5: (1.5603, -0.0046002, -0.22266, 1.6017, -6.7565, 20.36, -39.805, 47.813, -32.071, 9.3116),
    6: (98.9999, 0.050687, -0.36169, 1.4, -6.2971, 19.705, -39.078, 47.041, -31.292, 8.8904),
    7: (-99.0, -0.0083882, -0.50086, 2.0204, -7.0682, 16.503, -24.771, 22.834, -11.746, 2.5662),
    8: (-57.0215, -0.17231, -0.12135, -0.97132, 5.7184, -16.533, 28.818, -30.188, 17.136, -3.9335),
    9: (-99.0, -0.10387, -0.2768, 0.66994, -1.7038, 4.0119, -6.0709, 5.2413, -2.4008, 0.48321),
    10: (-99.0, -0.099993, -0.095016, 0.34788, -0.83128, 1.8253, -2.6351, 2.136, -0.89462, 0.15269),
    11: (99.0, -0.11673, -0.080658, 0.3043, -0.6632, 1.1636, -1.3156, 0.8631, -0.29873, 0.042204),
    12: (35.8696, 0.10958, -0.097921, 0.01533, -0.058817, 0.089526, -0.068385, 0.030766, -0.0075162, 0.00075527),
    13: (-20.4746, 0.13582, 0.086344, -0.20942, 0.11631, -0.011783, -0.013652, 0.0062368, -0.0010787, 6.9402e-05),
    14: (-99.0, -0.10932, 0.040235, -0.0038002, 0.024754, -0.023902, 0.0093236, -0.0018475, 0.00018629, -7.6428e-06),
    15: (-6.9293, -0.081176, 0.03095, -0.006106, -0.00062063, 0.00059247, -0.00011205, 5.7468e-06, 5.2076e-07, -5.0079e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5284, 0.666, 1.55),  # 1
    (5.711, 0.0775, None),
    (0.0, 0.03, None),
    (7.348, 0.23, 1.67),
    (3.6414, 0.2054, None),  # 5
    (-1000.0, 0.242, 1.54),
    (99.0, 0.1, None),
    (9.6133, 0.18, 1.55),
    (-99.0, 0.2, None),
    (-99.0, 0.2211, 1.67),  # 10
    (69.782, 0.4332, None),
    (10.9584, 0.4583, 1.55),
    (-2.0348, 0.14, None),
    (99.0, 0.49, 1.54),
    (1.1744, 0.2965, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.38, None),  # 17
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
