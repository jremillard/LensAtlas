"""Zoom lens for a digital camera, 6 elements, 7.2 to 20.9 mm, f/3.77 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d13, d15
    1: (22.155, 3.0, 9.5631),
    2: (10.403, 8.839, 9.5552),
    3: (3.5, 18.777, 9.5339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00014615, 2.8983e-07, 2.1769e-08, -3.6943e-10, 2.7015e-12),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (46.65, 1.62, 1.76743),  # 1
        (5.978, 2.9, None),
        (8.244, 2.28, 1.80518),
        (11.187, d4, None),
        (INF, 1.5, None),  # 5
        (21.5, 2.0, 1.51823),
        (-27.935, 0.2, None),
        (8.671, 1.979, 1.744),
        (24.168, 1.259, None),
        (-61.259, 2.86, 1.84666),  # 10
        (7.069, 1.75, None),
        (14.998, 2.44, 1.58144),
        (-11.904, d13, None),
        (INF, 4.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-12")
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
