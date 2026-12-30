"""Zoom lens, 7 elements, 6.03 to 22.94 mm, f/2.7 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d13, d15
    1: (16.5, 5.17, 3.95, 0.579442),
    2: (4.67, 8.96, 5.77, 0.578277),
    3: (0.69, 24.62, 1.0, 0.583815),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.71216, 0.000894917, -5.3807e-06, 1.191609e-08, 1.11975e-09),
    6: (-0.342673, -5.51323e-05, 1.21893e-06, 3.54443e-08, -3.54915e-09),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (85.239, 1.3, 1.80238),  # 1
        (5.262, 1.62, None),
        (9.055, 1.8, 1.84666),
        (25.992, d4, None),
        (INF, 0.64, None),  # 5
        (4.478, 2.0, 1.80238),
        (-26.613, 0.5, 1.69895),
        (3.659, 0.7, None),
        (12.478, 0.5, 1.69895),
        (6.194, 1.8, 1.58313),  # 10
        (-21.779, d11, None),
        (15.944, 1.3, 1.48749),
        (-139.647, d13, None),
        (INF, 2.0, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7019911B2/example-1")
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
