"""Zoom lens, 7 elements, 4.4 to 8.8 mm, f/2.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3, d9, d15
    1: (2.76, 0.65, 0.722465),
    2: (1.21, 1.78, 0.689262),
    3: (0.1, 3.33, 0.687476),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.396, 0.00209373, -0.000162524, 0.000220952, -2.31731e-05),
    7: (-8.236, 0.0016063, -0.00338827, -0.000372604, 0.0),
    9: (0.344, 0.00807095, -0.000793864, 0.0, 0.0),
    13: (0.0, 0.00388351, -0.000571375, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-6.328, 0.6, 1.6935),  # 1
        (3.092, 1.03, 1.81474),
        (11.872, d3, None),
        (3.024, 1.08, 1.6935),
        (36.382, 0.12, None),  # 5
        (INF, 0.1, None),
        (4.427, 0.99, 1.788),
        (-7.29, 1.2, 1.84666),
        (3.68, d9, None),
        (-7.523, 1.2, 1.8061),  # 10
        (-2.849, 0.16, None),
        (-2.632, 1.16, 1.497),
        (-6.396, 0.79, None),
        (INF, 0.5, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7540671B2/example-4-lens-table-8")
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
