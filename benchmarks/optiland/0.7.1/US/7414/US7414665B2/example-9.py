"""Zoom lens, 5 elements, 5.95 to 17.1 mm, f/3.05 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (13.06, 8.41),
    2: (6.02, 12.17),
    3: (1.87, 18.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.616, 4.19816e-05, 3.00998e-06, -5.10775e-07, 1.2572e-08),
    6: (-1.054, 0.000511035, 5.9852e-05, -7.4693e-06, 4.30043e-07),
    9: (-3.568, 0.00101719, 0.00029817, -5.10422e-05, 5.07257e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (37.425, 1.2, 1.8061),  # 1
        (4.34, 2.33, None),
        (8.271, 1.62, 1.84666),
        (16.244, d4, None),
        (INF, -0.69, None),  # 5
        (4.921, 3.18, 1.58313),
        (7.888, 1.19, 1.84666),
        (4.0, 2.21, 1.51633),
        (-18.22, d9, None),
        (INF, 1.4, 1.51633),  # 10
        (INF, 1.23, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7414665B2/example-9")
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
