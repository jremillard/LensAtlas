"""Zoom lens, 10 elements, 39.26 to 106.39 mm, f/4.11 to 8.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d20
    1: (0.8, 3.62, 13.75, 7.163665),
    2: (3.3, 5.49, 8.42, 19.78556),
    3: (14.26, 7.35, 0.79, 53.40609),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 3.0443e-05, 1.27917e-07, -1.51041e-09),
}  # fmt: skip


def rows(d4, d7, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-65.421, 1.2, 1.80518),  # 1
        (-269.332, 0.15, None),
        (30.81, 2.36, 1.60311),
        (-334.589, d4, None),
        (271.854, 1.2, 1.49171),  # 5
        (-452.343, 1.16, None),
        (INF, d7, None),
        (-14.877, 0.82, 1.51633),
        (40.105, 1.3, None),
        (26.105, 1.98, 1.80518),  # 10
        (-75.391, 1.48, None),
        (46.177, 1.0, 1.84666),
        (12.039, 4.96, 1.58313),
        (-18.62, d14, None),
        (-23.928, 2.6, 1.84666),  # 15
        (-17.982, 0.19, None),
        (-26.178, 1.3, 1.6968),
        (-415.88, 4.06, None),
        (-19.798, 1.5, 1.6968),
        (-59.681, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815320A/example-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
