"""Projection zoom lens for a liquid crystal projector, 13 elements, 53.7395 to 69.82 mm, f/1.8 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d15, d22, d26
    1: (15.94, 15.53, 11.17, 4.04, 12.0728),
    2: (6.71, 18.5, 7.81, 13.66, 12.0732),
    3: (1.1, 21.87, 4.96, 18.76, 12.0742),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.95682, 5.50527e-07, 1.9803e-11, -3.81162e-13, -1.30831e-16),
}  # fmt: skip


def rows(d8, d13, d15, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (103.418, 7.7, 1.66672),  # 1
        (618.272, 0.2, None),
        (127.652, 3.3, 1.49171),
        (34.874, 20.85, None),
        (-60.242, 2.6, 1.51633),  # 5
        (60.241, 2.65, None),
        (67.226, 5.65, 1.834),
        (317.496, d8, None),
        (119.27, 5.4, 1.7859),
        (-182.799, 9.05, None),  # 10
        (111.009, 8.45, 1.7859),
        (-44.894, 1.8, 1.84666),
        (-312.526, d13, None),
        (-63.074, 1.7, 1.51633),
        (80.273, d15, None),  # 15
        (6902.827, 2.3, 1.51742),
        (145.483, 4.4, None),
        (-522.549, 14.5, 1.72),
        (-31.435, 2.6, 1.80518),
        (-59.588, 0.2, None),  # 20
        (-2252.485, 3.3, 1.713),
        (-232.559, d22, None),
        (92.284, 9.25, 1.713),
        (-513.828, 9.9, None),
        (INF, 45.0, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285509B1/example-10")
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
