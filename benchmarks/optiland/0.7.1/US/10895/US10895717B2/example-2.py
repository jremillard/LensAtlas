"""Projection zoom lens with an image inside, 18 elements, 4.43 to 4.46 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d10, d12, d14
    1: (2.019, 14.125, 24.053),
    2: (2.048, 13.922, 24.227),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.27242491, 0.008662156848, -0.0005979883257, -1.193752467e-06, 2.519241919e-06, -9.447788977e-08, -4.015533219e-09, 2.991799232e-10, 1.554833828e-12, -4.473108241e-13, 3.649654114e-15, 3.755704385e-16, -5.784013754e-18, -1.809376883e-19, 3.670309035e-21, 4.667044533e-23, -1.127342159e-24, -4.989861801e-27, 1.379836243e-28),
    2: (-4.916831244, 0.008082261506, -0.0006861552452, 1.66174649e-05, -8.840117038e-07, 3.180903675e-07, -2.222228113e-08, -1.968919855e-10, 6.26890409e-11, -7.608651564e-13, -8.345769002e-14, 1.499778307e-15, 7.59300019e-17, -1.75209245e-18, -2.554955682e-20, 4.309396831e-22, 1.652388949e-23, -2.783877114e-25, 2.920444702e-28),
    21: (0.0, 7.321832983e-19, -4.674753076e-05, 5.119086825e-06, 5.923076187e-07, -9.9560232e-08, 4.736913686e-09, -2.221343627e-10, 2.141272582e-11, -7.50653316e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    22: (0.0, -3.288165826e-19, -3.606675429e-05, 4.738698501e-06, 2.576173454e-07, -3.267137839e-08, -3.326518333e-09, 4.087113163e-10, -6.1336226e-12, -2.508304412e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d14):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (-8.9598, 2.324, 1.53158),  # 1
        (-15.071, 14.747, None),
        (28.8372, 1.134, 1.90525),
        (15.5304, 3.777, None),
        (20.2642, 0.85, 1.90366),  # 5
        (10.7505, 8.515, None),
        (-36.0726, 1.985, 1.72047),
        (-27.9411, 0.552, None),
        (-23.3687, 1.517, 1.6968),
        (21.5644, d10, None),  # 10
        (42.1902, 6.713, 1.65412),
        (-34.5342, d12, None),
        (47.8868, 8.337, 1.72342),
        (-46.2036, d14, None),
        (120.6363, 5.335, 1.6516),  # 15
        (-15.5509, 1.666, 1.80518),
        (23.2665, 6.602, 1.497),
        (-24.2261, 1.361, None),
        (50.9414, 3.414, 1.713),
        (-85.8234, 42.339, None),  # 20
        (248.726, 2.957, 1.80625),
        (-84.9175, 42.958, None),
        (157.7357, 6.813, 1.51633),
        (-23.8075, 1.513, 1.72342),
        (-37.883, 50.568, None),  # 25
        (-50.4687, 2.008, 1.85026),
        (35.4488, 5.265, 1.497),
        (-41.5404, 0.529, None),
        (45.1503, 7.064, 1.497),
        (-63.4429, 14.64, None),  # 30
        (59.5028, 2.54, 1.89286),
        (845.1934, 12.783, None),
        (INF, 49.915, 1.51633),
        (INF, 0.0, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10895717B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
