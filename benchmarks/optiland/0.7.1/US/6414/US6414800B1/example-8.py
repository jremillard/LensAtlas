"""Zoom lens for video cameras, 13 elements, 1 to 7.82 mm, f/2.85 to 2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d20, d27
    1: (0.14, 3.19, 1.44, 0.8364093),
    2: (2.41, 0.92, 0.74, 1.546373),
    3: (3.05, 0.28, 1.11, 1.178348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-5.44933, 0.03579149, 0.00773545, -0.0791037, 0.0989082),
}  # fmt: skip


def rows(d5, d12, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (7.191, 0.24, 1.84666),  # 1
        (4.108, 1.09, 1.48749),
        (-29.65, 0.03, None),
        (3.612, 0.62, 1.696797),
        (11.629, d5, None),  # 5
        (11.021, 0.14, 1.804),
        (0.994, 0.54, None),
        (-3.274, 0.11, 1.719995),
        (5.236, 0.09, None),
        (2.063, 0.37, 1.84666),  # 10
        (-10.253, 0.1, 1.772499),
        (4.257, d12, None),
        (INF, 0.26, None),
        (2.296, 0.34, 1.583126),
        (10.31, 0.17, None),  # 15
        (8.535, 0.12, 1.761821),
        (2.545, 0.04, None),
        (3.479, 0.31, 1.518229),
        (-3.479, 0.29, None),
        (INF, d20, None),  # 20
        (-9.188, 0.28, 1.603112),
        (-3.192, 0.03, None),
        (2.764, 0.5, 1.48749),
        (-2.764, 0.1, 1.84666),
        (-9.694, 0.81, None),  # 25
        (INF, 0.59, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414800B1/example-8")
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
