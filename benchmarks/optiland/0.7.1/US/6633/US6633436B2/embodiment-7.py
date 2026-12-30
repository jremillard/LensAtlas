"""Zoom projection lens, 12 elements, 25.82 to 33.56 mm, f/1.7 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d15, d17, d22, d26
    1: (7.78, 11.21, 5.18, 9.5, 0.37, 2.454722),
    2: (3.75, 8.26, 6.59, 9.67, 5.76, 2.460622),
    3: (0.71, 5.02, 8.3, 9.08, 10.92, 2.461634),
}


def rows(d8, d12, d15, d17, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (84.911, 5.07, 1.62299),  # 1
        (-270.889, 0.15, None),
        (51.492, 1.71, 1.60311),
        (22.39, 8.02, None),
        (-54.854, 1.32, 1.60311),  # 5
        (43.535, 6.69, None),
        (67.853, 1.95, 1.834),
        (151.344, d8, None),
        (876.002, 2.36, 1.834),
        (-66.859, 1.91, None),  # 10
        (-31.164, 1.01, 1.72825),
        (-41.1, d12, None),
        (34.251, 3.86, 1.72),
        (-138.888, 1.65, None),
        (INF, d15, None),  # 15
        (66.903, 0.86, 1.51633),
        (21.836, d17, None),
        (-17.206, 1.17, 1.78472),
        (94.032, 7.11, 1.51633),
        (-21.71, 0.15, None),  # 20
        (-2571.385, 5.11, 1.6968),
        (-36.325, d22, None),
        (56.701, 4.24, 1.7859),
        (-280.783, 7.47, None),
        (INF, 41.5, 1.62299),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6633436B2/embodiment-7")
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
