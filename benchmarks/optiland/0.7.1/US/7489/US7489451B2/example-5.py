"""Zoom lens, 14 elements, 6 to 117 mm, f/2.88 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d19, d23, d25
    1: (1.0, 31.482, 4.78, 7.751, 0.997284),
    2: (28.202, 7.12, 12.754, 14.07, 0.994898),
    3: (50.891, 1.149, 40.179, 1.287, 0.986431),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -0.00013682746, -7.2457285e-07, -8.7262517e-08, 3.3174754e-09, -6.0857073e-11),
    20: (0.0, 2.6498358e-05, -8.0216661e-06, 4.7464775e-07, -8.9457829e-09, 0.0),
    23: (0.0, 8.4078718e-05, -1.1462763e-05, 6.7249678e-07, -1.0297467e-08, 1.1715768e-10),
}  # fmt: skip


def rows(d6, d12, d19, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (61.263, 2.5, 1.84666),  # 1
        (45.347, 0.01, 1.514),
        (45.347, 4.992, 1.497),
        (-574.326, 1.044, None),
        (47.758, 4.095, 1.58913),  # 5
        (79.399, d6, None),
        (37.682, 1.5, 1.834),
        (8.819, 6.021, None),
        (-20.677, 1.209, 1.497),
        (13.479, 0.01, 1.514),  # 10
        (13.479, 2.769, 1.84666),
        (55.128, d12, None),
        (INF, 2.12, None),
        (8.124, 2.622, 1.53048),
        (46.77, 1.75, None),  # 15
        (15.646, 0.892, 1.84666),
        (8.111, 1.53, None),
        (20.237, 1.952, 1.497),
        (-32.104, d19, None),
        (12.844, 2.455, 1.53048),  # 20
        (125.441, 0.01, 1.514),
        (125.441, 1.2, 1.62017),
        (32.666, d23, None),
        (INF, 3.5, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7489451B2/example-5")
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
