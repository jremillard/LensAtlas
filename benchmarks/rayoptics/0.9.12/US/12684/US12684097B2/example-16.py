"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d27, d31, d33, d44
    1: (9.04, 16.19, 15.32, 0.02),
    2: (9.68, 12.36, 18.51, 0.02),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.41727314, 0.0004669754, 1.6361657e-05, -1.0104847e-06, 1.3071561e-08, 3.4471561e-10, -1.216478e-11, 1.2927255e-14, 4.6690553e-15, -6.0718403e-17, -5.6997316e-19, 1.772247e-20, -5.14001e-23, -1.6130391e-24, 1.2665671e-26),
    2: (-16.0, 0.00084661077, -0.00013911943, 2.670888e-05, -3.5617152e-06, 3.3040664e-07, -2.1805993e-08, 1.0429844e-09, -3.6571572e-11, 9.4105103e-13, -1.7565437e-14, 2.313063e-16, -2.0358965e-18, 1.074173e-20, -2.5675701e-23),
    20: (-15.999997, -6.3733112e-05, 4.7722164e-05, -5.9873888e-06, 4.871794e-07, -9.3157555e-08, 1.035646e-08, -5.5251514e-10, 7.6856375e-12, 3.3609751e-13, 1.664921e-14, -2.9138558e-15, 1.1441536e-16, -1.6755342e-18, 5.3951048e-21),
    21: (-8.79e-06, -7.7958205e-05, 6.910052e-05, -2.9625159e-06, -3.2924594e-07, 2.9349275e-08, -1.5510016e-09, 8.389852e-11, -2.7988926e-12, 1.1573337e-14, 2.1561646e-16, 1.3965491e-16, -7.0854215e-18, 1.3092873e-19, -9.2754041e-22),
}  # fmt: skip


def rows(d27, d31, d33, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-31.25, 7.0, 1.491),  # 1
        (-60.5243, 3.3342, None),
        (57.2526, 3.5, 1.6968),
        (25.9802, 7.3721, None),
        (52.7212, 2.4998, 1.91082),  # 5
        (18.2958, 10.3474, None),
        (-51.1827, 0.7998, 1.6779),
        (42.1458, 13.34, None),
        (262.368, 6.1631, 1.834),
        (-46.1876, 1.3633, None),  # 10
        (62.4199, 2.0755, 1.89286),
        (215.7523, 19.7975, None),
        (-175.0287, 0.8003, 1.71736),
        (29.5175, 10.5101, 1.497),
        (-24.9812, 0.3008, None),  # 15
        (73.1877, 6.9755, 1.6968),
        (-29.509, 0.8007, 1.80518),
        (32.8448, 8.4583, 1.497),
        (-58.2748, 22.0183, None),
        (150.3992, 4.7, 1.491),  # 20
        (-179.0927, 12.7026, None),
        (1199.4971, 8.2253, 1.92286),
        (-63.0372, 22.4528, None),
        (32.9753, 6.6604, 1.91082),
        (61.2659, 20.9687, None),  # 25
        (-66.2652, 0.8416, 1.51742),
        (34.6021, d27, None),
        (-105.5662, 0.801, 1.51633),
        (52.2031, 5.9689, None),
        (275.2636, 5.0528, 1.804),  # 30
        (-42.4432, d31, None),
        (51.6332, 4.0647, 1.59282),
        (-103.6742, d33, None),
        (28.4045, 6.0965, 1.5168),
        (16.7942, 10.8938, None),  # 35
        (-15.0469, 0.8008, 1.80518),
        (-49.6173, 3.1805, 1.59282),
        (-17.847, 4.7162, None),
        (263.3946, 5.8253, 1.497),
        (-28.772, 3.6282, None),  # 40
        (53.7547, 4.4221, 1.91082),
        (-460.544, 18.0, None),
        (0.0, 25.0, 1.51633),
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
