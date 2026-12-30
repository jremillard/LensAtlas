"""Zoom lens, 6 elements, 6.108 to 17.644 mm, f/3.24 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (10.68, 3.68, 4.04),
    2: (3.49, 3.69, 8.76),
    3: (0.9, 3.68, 13.77),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (2.135, -0.000315464, -1.04123e-05, -2.90693e-07),
    4: (-1.605, -0.000613441, -1.89803e-05, -5.74661e-07),
    6: (-1.07, 0.000928135, 1.60749e-05, 9.55801e-07),
    9: (0.0, 0.00277025, 8.45677e-05, 2.817e-05),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (69.726, 0.5, 1.6935),  # 1
        (4.746, 1.96, None),
        (12.885, 1.36, 1.84666),
        (25.844, d4, None),
        (INF, -0.5, None),  # 5
        (4.943, 3.04, 1.7432),
        (25.95, 0.5, 1.71736),
        (3.545, 1.57, 1.51633),
        (-140.225, d9, None),
        (36.103, 1.08, 1.58393),  # 10
        (157.196, d11, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471459B2/example-14")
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
