"""Zoom lens, 7 elements, 5.93 to 22.74 mm, f/2.85 to 5.73. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d14, d16
    1: (20.07, 7.62, 2.78, 0.90014),
    2: (5.07, 16.28, 2.73, 0.900098),
    3: (1.14, 24.93, 2.68, 0.91256),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.99863, 0.000937155, -6.39487e-06, 8.78059e-09, 7.48206e-10),
    6: (-0.464253, 6.78602e-05, 1.90961e-06, 6.75275e-08, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (60.706, 1.4, 1.8596),  # 1
        (5.639, 1.8, None),
        (9.685, 2.15, 1.84666),
        (27.516, d4, None),
        (INF, -0.5, None),  # 5
        (5.422, 1.8, 1.80447),
        (8.653, 0.2, None),
        (6.686, 0.7, 1.761821),
        (4.624, 0.83, None),
        (15.406, 0.5, 2.187),  # 10
        (6.37, 1.8, 1.804),
        (-18.67, d12, None),
        (14.038, 1.5, 1.48749),
        (113.45, d14, None),
        (INF, 1.4, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227696B1/example-3")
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
