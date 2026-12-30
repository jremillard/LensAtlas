"""Zoom projection lens, 9 elements, 9.8 to 14.7 mm, f/1.91 to 2.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d8, d10, d16
    1: (38.4975, 7.151, 2.0),
    2: (20.7515, 8.121, 8.757),
    3: (11.01, 8.87, 14.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.24611e-05, -5.20836e-08, 1.04333e-10, -3.10919e-14, 0.0),
    4: (-0.25, 1.16691e-05, -5.42206e-08, -3.43475e-10, 1.85759e-12, -3.66766e-15),
    14: (0.0, 2.43293e-05, 2.68557e-08, 2.36833e-10, -1.00377e-12, 0.0),
}  # fmt: skip


def rows(d8, d10, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (37.59, 2.5, 1.84666),  # 1
        (21.906, 5.97, None),
        (33.952, 3.5, 1.525),
        (17.367, 13.04, None),
        (-63.934, 1.4, 1.7725),  # 5
        (39.536, 6.97, None),
        (55.456, 5.5, 1.80518),
        (-118.324, d8, None),
        (35.974, 3.14, 1.8061),
        (662.843, d10, None),  # 10
        (INF, 10.16, None),
        (-24.364, 3.5, 1.84666),
        (53.801, 4.2, 1.58913),
        (-38.784, 2.53, None),
        (180.219, 7.4, 1.497),  # 15
        (-21.179, d16, None),
        (47.236, 4.41, 1.48749),
        (-98.996, 5.0, None),
        (INF, 27.6, 1.5168),
        (INF, 3.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7667898B2/example-4")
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
