"""Zoom lens, 17 elements, 72.1 to 203.51 mm, f/2.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d16, d19, d32
    1: (12.13, 1.12, 25.33, 21.07, 55.05939),
    2: (29.14, 14.9, 14.53, 1.09, 55.05227),
    3: (36.75, 21.07, 0.51, 1.33, 55.0332),
}


def rows(d6, d9, d16, d19, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (171.95, 3.0, 1.80518),  # 1
        (115.156, 0.13, None),
        (121.598, 7.97, 1.497),
        (-407.029, 0.1, None),
        (99.019, 4.62, 1.497),  # 5
        (216.142, d6, None),
        (84.581, 1.3, 1.84666),
        (59.833, 7.16, 1.62012),
        (456.702, d9, None),
        (1538.228, 1.4, 1.804),  # 10
        (37.318, 4.99, None),
        (-131.265, 1.4, 1.58913),
        (35.604, 5.33, 1.84666),
        (455.335, 3.0, None),
        (-50.362, 1.4, 1.6968),  # 15
        (-418.859, d16, None),
        (188.059, 7.62, 1.497),
        (-34.077, 1.4, 1.834),
        (-52.306, d19, None),
        (INF, 1.0, None),  # 20
        (57.806, 4.65, 1.497),
        (-1836.788, 0.14, None),
        (32.883, 7.26, 1.497),
        (102.468, 7.85, None),
        (-371.499, 2.0, 1.60342),  # 25
        (36.388, 23.04, None),
        (167.965, 6.96, 1.54814),
        (-39.615, 6.98, None),
        (-28.542, 1.8, 1.834),
        (-78.734, 0.42, None),  # 30
        (61.694, 5.97, 1.7725),
        (244.286, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537259A/embodiment-5")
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
