"""Miniature camera lens, 7 elements, 3.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-15.5795, 0.18632, -0.29331, 0.35974, -0.37705, 0.25799, -0.10672, 0.025924, -0.0034155, 0.00018884),
    2: (-17.6658, 0.077461, -0.25711, 0.21707, -0.18666, 0.20177, -0.13537, 0.04828, -0.0086585, 0.00061861),
    3: (-15.8172, -0.00069115, 0.10838, -0.6012, 0.89231, -0.60126, 0.20728, -0.03724, 0.0037386, -0.00026584),
    4: (89.2223, -0.040539, 0.041006, -0.25235, 0.49095, -0.47214, 0.25221, -0.075903, 0.012046, -0.00078492),
    5: (43.7944, -0.060029, 0.24474, -0.85382, 1.5508, -1.6673, 1.0639, -0.3793, 0.065726, -0.0037132),
    6: (-15.5574, 0.083281, -0.17535, 0.61009, -1.4548, 2.0782, -1.8079, 0.93857, -0.26425, 0.030831),
    7: (-99.0, -0.078682, 0.1561, -0.38162, 0.64906, -0.67369, 0.4208, -0.15437, 0.030577, -0.0025201),
    8: (5.5905, -0.12304, 0.15962, -0.41644, 0.6463, -0.5893, 0.32611, -0.10682, 0.019026, -0.001421),
    9: (-28.1862, 0.0080908, 0.14675, -0.42248, 0.53021, -0.42066, 0.214, -0.067231, 0.01184, -0.00088983),
    10: (-99.0, 0.061535, -0.085396, 0.072669, -0.066558, 0.036571, -0.011123, 0.0018816, -0.00016667, 6.0429e-06),
    11: (-70.6702, 0.20537, -0.40422, 0.34685, -0.1955, 0.067731, -0.013097, 0.0011892, -1.7488e-05, -2.7071e-06),
    12: (-99.0, 0.14149, -0.22673, 0.15033, -0.063409, 0.017538, -0.0030786, 0.00032642, -1.8961e-05, 4.6163e-07),
    13: (-8.409, -0.21943, 0.10847, -0.037247, 0.010243, -0.0020475, 0.00027125, -2.224e-05, 1.017e-06, -1.9776e-08),
    14: (-4.6539, -0.14665, 0.078921, -0.029419, 0.007343, -0.0012115, 0.00012861, -8.386e-06, 3.0404e-07, -4.6707e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9122, 0.394, 1.55),  # 1
    (1.9743, 0.1291, None),
    (2.1426, 0.5502, 1.55),
    (-14.9185, 0.0725, None),
    (9.4777, 0.273, 1.67),  # 5
    (3.104, 0.3412, None),
    (9.45, 0.3725, 1.65),
    (9.1036, 0.2809, None),
    (4.685, 0.3727, 1.55),
    (16.5473, 0.21, None),  # 10
    (6.2665, 0.4105, 1.65),
    (3.6427, 0.105, None),
    (1.3312, 0.552, 1.55),
    (1.1137, 0.2754, None),
    (0.0, 0.2205, 1.52),  # 15
    (0.0, 0.6697, None),  # 16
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
