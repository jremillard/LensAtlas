"""Projection zoom lens, 15 elements, 1 to 2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d12, d14, d17, d26, d30
    1: (1.026, 2.393, 0.124, 0.597, 0.03, -0.0006761985),
    2: (0.344, 1.591, 1.204, 0.159, 0.871, -0.001136868),
    3: (0.1679, 0.0204, 1.6465, 0.2621, 2.0709, -0.001664504),
}


def rows(d9, d12, d14, d17, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (3.551, 0.481, 1.7292),  # 1
        (11.772, 0.008, None),
        (3.255, 0.105, 1.755),
        (1.536, 0.569, None),
        (-27.174, 0.084, 1.8052),  # 5
        (1.804, 0.448, None),
        (-3.918, 0.837, 1.8061),
        (-2.188, 0.084, 1.5163),
        (6.214, d9, None),
        (3.409, 0.084, 1.8052),  # 10
        (1.438, 0.555, 1.8),
        (-11.26, d12, None),
        (2.998, 0.232, 1.6516),
        (-31.051, d14, None),
        (INF, 0.084, None),  # 15
        (-2.503, 0.054, 1.6259),
        (-8.194, d17, None),
        (2.459, 0.211, 1.7995),
        (1.633, 0.108, None),
        (-15.883, 0.175, 1.497),  # 20
        (-1.511, 0.082, None),
        (-0.995, 0.059, 1.7859),
        (3.62, 0.322, 1.497),
        (-1.513, 0.008, None),
        (9.298, 0.417, 1.497),  # 25
        (-1.432, d26, None),
        (7.207, 0.256, 1.618),
        (-4.484, 0.376, None),
        (INF, 2.934, 1.5163),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8699152B2/example-4")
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
