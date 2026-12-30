"""Lithography lens for 157.624 nm, 4 times smaller, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.624  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 55.0134  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.06101e-07, 1.00406e-11, 3.26543e-15, -1.24906e-18, 1.77233e-22, -1.20316e-26),
    5: (0.0, -1.20987e-07, -5.72817e-12, 1.48225e-15, -1.04507e-19, 1.30629e-24, 1.10384e-28),
    10: (0.0, 8.4692e-08, -1.04493e-10, -3.32058e-14, -5.30752e-18, 4.45062e-23, -4.95104e-26),
    12: (0.0, -2.74928e-07, 1.92175e-10, 4.48364e-14, 3.23238e-18, 1.73078e-21, 4.25241e-25),
    17: (0.0, -5.98724e-08, 1.37628e-11, 1.4511e-15, -2.32803e-19, 5.15684e-23, -5.58296e-27),
    26: (0.0, -6.13777e-08, -1.21896e-11, 1.22783e-15, -5.72693e-19, -4.77527e-23, 2.75975e-27),
    27: (-2263.16, -6.41287e-08, 9.3986e-12, 1.19937e-15, -1.82871e-18, 2.99109e-22, -2.1604e-26),
    30: (0.0, -1.68914e-08, 1.1935e-11, -2.75541e-15, 1.34646e-19, 4.71385e-23, -5.94448e-27),
    33: (0.0, 9.36074e-10, -4.28253e-13, -7.46527e-16, -1.53426e-21, 6.74747e-24, -7.35655e-28),
    40: (0.0, -8.4507e-09, 1.41195e-12, 1.50504e-16, 1.26991e-20, -4.375e-25, 1.31886e-29),
    51: (0.0, 3.58298e-07, -2.39947e-11, -1.91987e-15, 8.1651e-19, -1.44401e-22, 4.59232e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-95.6812, 12.1641, 1.559238),  # 1
    (173.25208, 22.6963, None),
    (3267.49862, 36.4883, 1.559238),
    (-125.92446, 1.0079, None),
    (349.1788, 34.1054, 1.559238),  # 5
    (-167.00762, 1.0, None),
    (168.52097, 34.6434, 1.559238),
    (-524.21727, 1.0908, None),
    (132.45374, 27.5236, 1.559238),
    (64.16275, 20.711, None),  # 10
    (1452.10031, 12.946, 1.559238),
    (78.82527, 21.3753, None),
    (-182.42797, 12.15, 1.559238),
    (177.47117, 18.1356, None),
    (-125.6248, 22.1279, 1.559238),  # 15
    (-457.24838, 1.4207, None),
    (-597.81461, 33.2038, 1.559238),
    (-125.46324, 1.0, None),
    (8309.27276, 29.0754, 1.559238),
    (-202.66426, 1.0, None),  # 20
    (363.77205, 33.7749, 1.4859),
    (-277.11941, 1.1938, None),
    (480.33249, 22.5424, 1.559238),
    (-585.72897, 1.2902, None),
    (224.18301, 29.2532, 1.559238),  # 25
    (121.00176, 17.0007, None),
    (-2572.61582, 12.7356, 1.559238),
    (91.67295, 31.1501, None),
    (-116.20584, 18.7618, 1.559238),
    (291.88952, 2.4395, None),  # 30
    (373.66307, 31.7541, 1.4859),
    (-149.30453, 2.1638, None),
    (218.03538, 42.6153, 1.4859),
    (-137.56852, 4.4336, None),
    (-144.61706, 20.0, 1.559238),  # 35
    (658.12705, 5.0, None),
    (0.0, 5.0, None),
    (301.50853, 42.581, 1.4859),
    (-150.32227, 3.3936, None),
    (-135.39762, 12.0, 1.559238),  # 40
    (-313.24923, 1.0, None),
    (221.91051, 41.2552, 1.4859),
    (-205.8741, 1.7016, None),
    (-196.0966, 20.0, 1.559238),
    (356.77528, 1.0, None),  # 45
    (170.21571, 35.1606, 1.4859),
    (-896.09753, 1.0, None),
    (86.85349, 32.8922, 1.559238),
    (228.35708, 1.0408, None),
    (82.89042, 26.1671, 1.559238),  # 50
    (594.96633, 2.2109, None),
    (563.74043, 13.0, 1.559238),
    (81.77976, 2.0045, None),
    (90.6244, 17.9449, 1.559238),
    (153.17398, 13.6725, None),  # 55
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
