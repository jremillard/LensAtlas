"""Zoom lens, 17 elements, 36.03 to 196.04 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23, d29, d33
    1: (1.867, 27.372, 13.504, 1.622, 41.454358),
    2: (31.345, 14.948, 8.013, 19.595, 41.444018),
    3: (49.843, 2.741, 6.066, 33.04, 41.594263),
}


def rows(d5, d13, d23, d29, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (352.2511, 2.29, 1.80518),  # 1
        (78.5728, 7.98, 1.618),
        (-221.4068, 0.2, None),
        (61.6679, 4.86, 1.72),
        (165.8793, d5, None),  # 5
        (131.4563, 1.42, 1.804),
        (19.3079, 5.0216, None),
        (-48.9816, 1.39, 1.788),
        (97.3482, 0.1905, None),
        (36.9123, 4.7, 1.84666),  # 10
        (-63.4051, 1.7, None),
        (-33.2626, 1.39, 1.7725),
        (933.4244, d13, None),
        (INF, 0.9524, None),
        (65.4971, 4.98, 1.60729),  # 15
        (-52.3558, 0.19, None),
        (67.4426, 5.8, 1.51742),
        (-33.7413, 1.4, 1.7552),
        (-2224.3729, 1.4146, None),
        (31.5731, 4.95, 1.53172),  # 20
        (148.5652, 8.7098, None),
        (-94.8911, 1.57, 1.8061),
        (46.4585, d23, None),
        (-1836.2174, 3.75, 1.51454),
        (-42.0029, 0.2, None),  # 25
        (78.329, 7.3, 1.51742),
        (-27.3994, 1.2365, None),
        (-24.7529, 1.46, 1.834),
        (-65.7735, d29, None),
        (313.3376, 3.6, 1.5927),  # 30
        (-97.1419, 0.135, None),
        (-80.2502, 2.45, 1.7859),
        (-625.9883, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4789229A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
