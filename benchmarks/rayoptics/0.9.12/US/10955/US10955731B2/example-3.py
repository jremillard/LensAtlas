"""Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.4 to 2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.05  # no value depends on it

POSITIONS = {  # d26, d29, d40
    1: (19.5352, 3.1043, 0.4055),
    2: (18.1739, 3.5351, 1.336),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.761482686, 0.0451236196, -0.0126832345, 0.00118649237, 0.001025752, -0.000479061453, 5.43139003e-05, 1.68123648e-05, -5.47284336e-06, 1.0463897e-07, 1.61246044e-07, -1.79799994e-08, -1.8925927e-09, 4.20390648e-10, 7.54048375e-13, -4.17610873e-12, 1.61892939e-13, 1.56801092e-14, -9.5858413e-16),
    2: (-1.034882007, 0.0529493625, -0.0237174957, 0.00616545515, -0.000350714107, -0.00019632553, 5.35497728e-06, 2.4270466e-05, -5.52289167e-06, -4.2836778e-07, 2.82413489e-07, -1.49899687e-08, -5.75522421e-09, 6.94734821e-10, 4.37519396e-11, -1.02641668e-11, 1.33001883e-13, 5.29763279e-14, -2.50709553e-15),
    23: (-2.01012276, 0.0, 0.00556563185, -0.00165861101, 0.00260607923, -0.00163344667, 9.3674351e-05, 0.00024866459, -8.0974085e-05, -7.32412644e-06, 8.90299508e-06, -1.14608865e-06, -3.5982382e-07, 1.05132658e-07, 2.20234253e-09, -3.28323187e-09, 1.96286547e-10, 3.61083968e-11, -3.55947028e-12),
    24: (-2.40818506, 0.0, 0.00429582309, -0.000431415588, 0.000236523159, 0.000400351, -0.000356136045, 1.31786922e-06, 6.22012977e-05, -1.18625104e-05, -3.73526892e-06, 1.27405227e-06, 5.91018853e-08, -5.70456948e-08, 2.58032203e-09, 1.20000939e-09, -1.13308152e-10, -9.79537045e-12, 1.25650796e-12),
}  # fmt: skip


def rows(d26, d29, d40):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-6.4992, 1.1189, 1.53158),  # 1
        (-80.686, 0.7184, None),
        (9.6798, 0.3596, 1.7725),
        (4.6597, 1.032, None),
        (7.023, 0.2498, 1.84666),  # 5
        (3.6203, 0.9385, None),
        (6.2157, 0.2198, 1.7725),
        (2.8299, 3.3271, None),
        (-3.9797, 1.3704, 1.48749),
        (-14.461, 0.0864, None),  # 10
        (-9.6753, 1.5042, 1.51742),
        (-6.1983, 0.506, None),
        (17.0509, 0.4524, 1.80518),
        (-77.0485, 0.3472, None),
        (0.0, 2.2863, 1.7725),  # 15
        (-11.5596, 8.5111, None),
        (8.0765, 2.4741, 1.497),
        (-6.3664, 0.2597, 1.84666),
        (-19.2198, 0.0436, None),
        (0.0, 0.2498, 1.84666),  # 20
        (5.7933, 3.0712, 1.497),
        (-8.2588, 0.637, None),
        (-4.254, 0.6793, 1.51007),
        (-3.9026, 5.4671, None),
        (13.9738, 1.725, 1.80518),  # 25
        (-96.4104, d26, None),
        (9.4762, 0.1998, 1.84666),
        (4.898, 1.7003, 1.8061),
        (0.0, d29, None),
        (35.8629, 0.1998, 1.84666),  # 30
        (5.0353, 1.8454, 1.48749),
        (-16.8042, 0.1638, None),
        (11.8313, 0.4924, 1.80518),
        (0.0, 0.0, None),
        (0.0, 3.7897, None),  # 35
        (-3.9288, 0.1998, 1.7725),
        (5.95, 1.5626, 1.497),
        (-5.95, 0.08, None),
        (19.5907, 1.655, 1.497),
        (-4.9591, d40, None),  # 40
        (28.6953, 0.7469, 1.84666),
        (-28.6953, 2.5458, None),
        (0.0, 5.2049, 1.51633),
        (0.0, 0.0, None),  # 44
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
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
