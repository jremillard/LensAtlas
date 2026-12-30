"""Zoom lens, 11 elements, 1 to 9.53 mm, f/1.4 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d22
    1: (0.15, 3.49, 1.03, 0.8791641),
    2: (1.69, 1.95, 0.52, 1.398783),
    3: (3.23, 0.41, 1.02, 0.9319963),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.0152936, 0.000543699, -0.000140802),
}  # fmt: skip


def rows(d5, d11, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (6.2547, 0.1967, 1.80518),  # 1
        (3.5759, 1.082, 1.60311),
        (-30.3231, 0.0328, None),
        (2.9832, 0.4426, 1.56384),
        (5.0666, d5, None),  # 5
        (4.0415, 0.1311, 1.7725),
        (1.1823, 0.5492, None),
        (-2.0326, 0.1311, 1.7725),
        (2.0326, 0.1967, None),
        (2.5979, 0.2787, 1.84666),  # 10
        (300.3997, d11, None),
        (INF, 0.3279, None),
        (2.8881, 0.7705, 1.58313),
        (-3.2787, 0.1639, 1.713),
        (-6.1181, d15, None),  # 15
        (4.2912, 0.1311, 1.84666),
        (1.806, 0.7869, 1.48749),
        (-3.562, 0.0246, None),
        (3.195, 0.3279, 1.48749),
        (9.8816, 0.9836, None),  # 20
        (INF, 0.6557, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-2")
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
