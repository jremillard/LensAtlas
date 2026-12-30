"""Projection zoom lens with an image inside, 23 elements, 5.68 to 6.24 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32  # not given in the patent
EPD = 0.28  # no value depends on it

POSITIONS = {  # d12, d16, d22, d24, d44
    1: (3.52, 51.36, 10.45, 1.56, 1.623258),
    2: (0.64, 48.26, 14.03, 3.96, 1.603888),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17
    1: (-2.286141, 0.00037696758, 1.6795005e-05, -1.1297124e-06, 1.8031143e-08, 3.5362746e-10, -1.6549243e-11, 7.3769434e-14, 6.3582032e-15, -1.0687955e-16, -7.0004535e-19, 3.0564451e-20, -1.1684898e-22, -2.83952e-24, 2.3282706e-26, 0.0),
    2: (26984.54, 0.00080671402, -0.0001630008, 3.2311074e-05, -4.4911458e-06, 4.3693966e-07, -3.0236478e-08, 1.5156855e-09, -5.5693748e-11, 1.5018108e-12, -2.9377786e-14, 4.0543628e-16, -3.7399318e-18, 2.0678708e-20, -5.1792265e-23, 0.0),
    9: (0.0, 0.0, -4.9722988e-05, -8.2870156e-07, 4.3235706e-07, -1.6479538e-08, -1.3743295e-09, 1.1438027e-10, -1.5758332e-13, -1.8762842e-13, 4.3975807e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, -5.0765198e-05, 2.3084755e-06, 8.7553592e-08, -1.3873767e-08, 2.398594e-10, 3.1812848e-11, -1.1655003e-12, -2.5921748e-14, 1.25323e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, -2.8474225e-20, 7.752577e-06, -9.2140729e-07, -3.2446659e-09, -1.2673561e-09, 2.988677e-10, -1.4835091e-12, -1.6294031e-12, 5.6383423e-14, 2.8808734e-15, -1.6197039e-16, -1.8943028e-18, 1.7583613e-19, 3.3076555e-22, -6.7514725e-23),
    24: (0.0, 0.0, 1.6846161e-05, -1.6987328e-06, 6.4563536e-08, 2.9162065e-10, -2.1551331e-10, 9.7485839e-12, 1.8132581e-13, -2.1893557e-14, 1.8203714e-18, 2.2593941e-17, -5.378022e-20, -1.1699419e-20, 1.4394519e-23, 2.4292114e-24),
}  # fmt: skip


def rows(d12, d16, d22, d24, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-33.7545, 4.6577, 1.491),  # 1
        (8774.2423, 6.4431, None),
        (82.8514, 2.9003, 1.6516),
        (31.5052, 10.7528, None),
        (91.3359, 2.1004, 1.883),  # 5
        (21.794, 11.5382, None),
        (-2270.2574, 1.6006, 1.55032),
        (93.7153, 3.5427, None),
        (37.9561, 5.76, 1.497),
        (35.4716, 3.9433, None),  # 10
        (-316.1448, 7.8804, 1.84666),
        (-283.697, d12, None),
        (165.7776, 5.0217, 1.6516),
        (-80.7911, 0.4005, None),
        (143.2131, 3.0002, 1.55032),  # 15
        (-246.8528, d16, None),
        (85.4495, 10.3523, 1.6516),
        (-60.8542, 0.2838, None),
        (81.8067, 14.9412, 1.61997),
        (-33.7235, 2.919, 1.76182),  # 20
        (35.1867, 11.2572, 1.497),
        (1139.3782, d22, None),
        (-53.9733, 4.5537, 1.84666),
        (-52.2615, d24, None),
        (319.4043, 18.3273, 2.00178),  # 25
        (-114.2512, 26.3432, None),
        (56.6691, 2.7986, 1.883),
        (27.5298, 16.4469, 1.80518),
        (56.4403, 55.9519, None),
        (200.3765, 8.5555, 1.84666),  # 30
        (-103.4305, 68.5472, None),
        (30.6253, 4.1931, 1.83481),
        (886.4823, 1.085, None),
        (-760.666, 1.2, 1.60342),
        (21.3021, 9.2849, None),  # 35
        (-23.4872, 1.2004, 1.80518),
        (107.8894, 6.2196, 1.55032),
        (-28.922, 0.2005, None),
        (93.1084, 7.6688, 1.497),
        (-36.5956, 29.075, None),  # 40
        (54.88, 13.5193, 1.89286),
        (762.1459, 13.1, None),
        (0.0, 32.3, 1.51633),
        (0.0, d44, None),  # 44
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
