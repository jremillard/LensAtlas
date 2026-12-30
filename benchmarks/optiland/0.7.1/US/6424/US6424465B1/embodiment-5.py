"""Converter lens, 15 elements, 26.266 to 45.406 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16, d26, d32
    1: (3.035, 3.01286, 20.53954, 1.2399),
    2: (8.14178, 9.71541, 8.73021, 1.2399),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, 0.00016106, 1.1671e-06, -3.7998e-08, 4.248e-10),
}  # fmt: skip


def rows(d10, d16, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (72.79699, 2.6, 1.80518),  # 1
        (42.11701, 13.5, 1.51633),
        (-114.65443, 0.2, None),
        (25.67161, 8.0, 1.51633),
        (33.28349, 14.5, None),  # 5
        (444.21147, 4.0, 1.72825),
        (-29.88084, 1.5, 1.7432),
        (33.15908, 3.5, None),
        (-80.0, 2.0, 1.56384),
        (460.66932, d10, None),  # 10
        (24.48279, 1.3, 1.804),
        (9.03807, 2.75, None),
        (-64.22243, 1.1, 1.62041),
        (16.64281, 0.6, None),
        (13.25307, 2.5, 1.84666),  # 15
        (31.08525, d16, None),
        (INF, 1.0, None),
        (25.87268, 2.2, 1.804),
        (-53.10268, 0.2, None),
        (10.85583, 3.9, 1.6393),  # 20
        (-16.3258, 4.0, 1.7847),
        (8.29724, 0.9, None),
        (104.53267, 1.95, 1.48749),
        (-30.45893, 4.45, None),
        (16.98763, 2.25, 1.8044),  # 25
        (41.3698, d26, None),
        (132.1518, 2.5, 1.60602),
        (-36.47286, 1.0, None),
        (INF, 2.59, 1.5168),
        (INF, 1.5, None),  # 30
        (INF, 0.75, 1.5168),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6424465B1/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
