"""Projection lens, 32 elements, 5.704 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 52
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 4.387e-06, -2.3855e-09, 1.2418e-12, -2.2387e-16, 0.0),
    38: (0.0, 1.8717e-05, -2.9859e-08, 4.1374e-11, -4.0688e-14, 1.7008e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (93.044, 6.325, 1.834),  # 1
    (52.841, 10.387, None),
    (69.302, 4.677, 1.91082),
    (41.509, 16.683, None),
    (706.256, 6.16, 1.80835),  # 5
    (78.641, 7.343, None),
    (232.643, 3.164, 1.80518),
    (40.509, 14.676, None),
    (-250.133, 2.601, 1.5941),
    (51.73, 19.396, None),  # 10
    (-29.417, 2.84, 1.84666),
    (-112.544, 7.838, None),
    (-58.719, 7.434, 1.9165),
    (-43.264, 1.0, None),
    (-233.847, 13.9, 1.834),  # 15
    (-59.382, 0.2, None),
    (100.995, 9.436, 1.834),
    (INF, 71.563, None),
    (-93.802, 1.531, 1.762),
    (43.096, 3.208, None),  # 20
    (65.068, 7.206, 1.437),
    (-47.003, 0.3, None),
    (76.284, 6.51, 1.437),
    (-70.007, 2.0, None),
    (63.598, 1.907, 1.8061),  # 25
    (32.523, 5.302, None),
    (52.379, 7.438, 1.437),
    (-141.175, 0.3, None),
    (58.372, 12.131, 1.437),
    (-40.041, 0.303, None),  # 30
    (-64.63, 2.323, 1.8061),
    (99.723, 0.3, None),
    (43.103, 10.421, 1.437),
    (-64.806, 0.3, None),
    (INF, 2.307, 1.8),  # 35
    (28.733, 10.52, None),
    (200.231, 8.68, 1.80835),
    (-43.913, 3.5, None),
    (66.962, 5.533, 1.80518),
    (INF, 4.087, None),  # 40
    (42.533, 5.125, 1.79952),
    (106.373, 7.5, None),
    (INF, 16.1, None),
    (-30.021, 4.045, 1.5168),
    (-22.143, 1.943, None),  # 45
    (-22.311, 1.528, 1.70154),
    (62.598, 7.531, None),
    (-42.237, 6.135, 1.84666),
    (-23.89, 18.241, None),
    (-142.567, 6.894, 1.5168),  # 50
    (-32.399, 33.293, None),
    (INF, 5.171, None),
    (INF, 5.292, 1.437),
    (-34.573, 2.309, None),
    (-32.443, 1.741, 1.8),  # 55
    (54.105, 0.971, None),
    (40.839, 10.498, 1.437),
    (-34.933, 0.316, None),
    (70.37, 4.805, 1.59282),
    (-177.66, 11.478, None),  # 60
    (-24.901, 2.092, 1.72342),
    (184.006, 3.275, None),
    (INF, 13.182, 1.55032),
    (-31.309, 2.0, None),
    (189.191, 7.297, 1.80518),  # 65
    (-85.061, 16.0, None),
    (INF, 70.0, 1.5168),
    (INF, 4.0, None),
    (INF, 3.0, 1.48749),
    (INF, 1.5, None),  # 70
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11409191B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
