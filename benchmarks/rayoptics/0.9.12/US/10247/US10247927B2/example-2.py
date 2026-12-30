"""Projection zoom lens with an image inside, 23 elements, 6.34 to 6.66 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34  # not given in the patent
EPD = 0.32  # no value depends on it

POSITIONS = {  # d27, d31, d33, d44
    1: (8.53, 26.6, 10.41, 1.226281),
    2: (9.95, 20.99, 14.6, 1.223836),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.22463406, 0.00032613996, 8.3596205e-06, -4.2016709e-07, 4.4323836e-09, 9.3506513e-11, -2.6378717e-12, 2.0544121e-15, 6.5217158e-16, -6.7868336e-18, -5.1050362e-20, 1.2847964e-21, -2.9819973e-24, -7.5443485e-26, 4.5974345e-28),
    2: (-15.999999, 0.00056729572, -7.2077418e-05, 1.1130131e-05, -1.192472e-06, 8.8878392e-08, -4.7128424e-09, 1.811088e-10, -5.1022909e-12, 1.0548542e-13, -1.5819586e-15, 1.6737201e-17, -1.1836093e-19, 5.0174322e-22, -9.6362739e-25),
    20: (-16.0, -2.1940619e-05, 2.4712723e-05, -2.4653262e-06, 1.6502151e-07, -2.5045504e-08, 2.2390745e-09, -9.5801696e-11, 1.0743948e-12, 3.7692915e-14, 1.4993653e-15, -2.1084521e-16, 6.6516332e-18, -7.8264647e-20, 2.1005731e-22),
    21: (-6.2188357, -2.0690856e-05, 3.2551947e-05, -1.0652502e-06, -1.0724668e-07, 7.9032131e-09, -3.354701e-10, 1.4536588e-11, -3.8913627e-13, 1.3035044e-15, 1.9491801e-17, 1.0106423e-17, -4.1192407e-19, 6.1157273e-21, -3.480936e-23),
}  # fmt: skip


def rows(d27, d31, d33, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-38.8948, 8.7124, 1.491),  # 1
        (-85.9484, 4.08, None),
        (76.7479, 4.3562, 1.6968),
        (32.1961, 8.7938, None),
        (60.9856, 4.3553, 1.91082),  # 5
        (21.7102, 11.9862, None),
        (-69.5592, 1.5435, 1.6779),
        (39.3982, 22.6667, None),
        (389.0571, 8.7052, 1.834),
        (-59.0949, 1.893, None),  # 10
        (77.4454, 2.4799, 1.89286),
        (215.5324, 31.5773, None),
        (-173.6166, 1.5567, 1.71736),
        (36.7946, 14.7432, 1.497),
        (-31.3946, 0.3744, None),  # 15
        (83.7757, 11.9376, 1.6968),
        (-34.3955, 1.7775, 1.80518),
        (42.6694, 11.5185, 1.497),
        (-71.6451, 20.02, None),
        (-160.7868, 5.8498, 1.491),  # 20
        (-89.3202, 18.0692, None),
        (303.3488, 10.4863, 1.80518),
        (-79.1122, 29.0123, None),
        (35.3996, 8.6345, 1.80518),
        (80.5805, 16.7301, None),  # 25
        (-71.1261, 1.644, 1.51742),
        (49.7091, d27, None),
        (-113.3374, 1.5151, 1.51633),
        (55.6338, 2.9322, None),
        (153.6165, 6.223, 1.804),  # 30
        (-48.3707, d31, None),
        (69.9069, 3.1546, 1.59282),
        (-119.4918, d33, None),
        (34.9272, 5.401, 1.53172),
        (21.4022, 9.0568, None),  # 35
        (-17.2184, 1.1226, 1.80518),
        (-169.3023, 5.3285, 1.59282),
        (-22.0459, 0.0383, None),
        (253.625, 7.1006, 1.497),
        (-30.0789, 16.2734, None),  # 40
        (67.8724, 6.2187, 1.89286),
        (-294.3287, 22.4034, None),
        (0.0, 31.1159, 1.51633),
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
