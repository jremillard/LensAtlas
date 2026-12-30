"""Zoom lens, 9 elements, 1 to 2 mm, f/2 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16, d18, d20
    1: (1.88, 0.91, 0.39, 0.141175),
    2: (0.92, 1.59, 0.35, 0.141548),
    3: (0.41, 2.26, 0.32, 0.142965),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.113188, 0.000150616, -0.251746, 0.347476, -0.263121),
    10: (0.0, -0.0271823, 0.0214414, -0.025264, 0.0, 0.0),
    17: (0.0, -0.0350857, 0.0308965, 0.184237, -0.640556, 0.597621),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (7.477, 0.21, 1.6747),  # 1
        (1.046, 0.2, None),
        (2.556, 0.1, 1.72825),
        (1.145, 0.19, None),
        (1.463, 0.27, 1.84666),  # 5
        (4.613, d6, None),
        (INF, 0.0, None),
        (1.381, 0.25, 1.6935),
        (6.37, 0.03, None),
        (1.615, 0.29, 1.6935),  # 10
        (-4.778, 0.04, None),
        (-2.13, 0.14, 1.51633),
        (0.907, 0.14, None),
        (-70.592, 0.08, 1.84666),
        (0.99, 0.35, 1.772499),  # 15
        (-1.991, d16, None),
        (1.819, 0.29, 1.58313),
        (-38.968, d18, None),
        (INF, 0.43, 1.54427),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6822808B2/example-4")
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
