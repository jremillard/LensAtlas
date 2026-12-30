"""Zoom lens, 10 elements, 1 to 9.5 mm, f/1.85 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.2, 3.34, 1.23, 1.137858),
    2: (3.32, 0.22, 1.23, 1.149182),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.01664, 0.001065, -0.002413),
    17: (0.0, 0.001917, -0.001041, -0.009156),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (8.874, 0.1562, 1.80518),  # 1
        (3.819, 0.625, 1.60311),
        (-106.663, 0.0521, None),
        (3.567, 0.4479, 1.7725),
        (9.694, d5, None),  # 5
        (3.249, 0.125, 1.883),
        (0.918, 0.5763, None),
        (-1.304, 0.125, 1.51742),
        (1.624, 0.2917, 1.84666),
        (-41.068, d10, None),  # 10
        (INF, 0.2188, None),
        (3.348, 0.5312, 1.58313),
        (-5.727, d13, None),
        (3.485, 0.1458, 1.84666),
        (1.44, 0.0139, None),  # 15
        (1.496, 0.7812, 1.58313),
        (-2.804, 0.8333, None),
        (INF, 0.8333, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5363242A/example-2")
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
print(json.dumps(out))
