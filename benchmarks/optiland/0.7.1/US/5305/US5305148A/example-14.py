"""Zoom lens, 4 elements, 39.33 to 67.8 mm, f/5.8 to 9.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (12.5, 16.57, 10.031594),
    2: (11.74, 12.15, 20.083109),
    3: (9.67, 7.63, 37.755572),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -2.079e-05, -2.835e-08, -4.861e-11),
    7: (0.0, 2.627e-05, 9.85e-08, 3.187e-10),
}  # fmt: skip


def rows(d2, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-51.31, 1.2, 1.69895),  # 1
        (-384.19, d2, None),
        (30.19, 4.0, 1.497),
        (-28.23, 1.09, None),
        (INF, 7.73, None),  # 5
        (-83.82, 3.0, 1.49171),
        (-34.7, d7, None),
        (-42.4, 2.0, 1.7859),
        (59.99, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305148A/example-14")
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
