"""Zoom lens, 7 elements, 2.9 to 9.35 mm, f/1.25 to 2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.14  # no value depends on it

POSITIONS = {  # d6, d7, d13, d15, d17
    1: (22.2, 7.92, 3.35, 2.9, 1.98745),
    2: (5.82, 4.56, 2.4, 7.21, 1.98876),
    3: (2.88, 1.2, 1.45, 11.52, 1.99511),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-1.30558, 5.27322e-05, 6.81035e-07, 4.31956e-09),
    9: (0.0, 0.000164904, 9.97833e-07, 7.65853e-09),
}  # fmt: skip


def rows(d6, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (22.28, 1.5, 1.883),  # 1
        (7.771, 6.65, None),
        (-19.993, 0.75, 1.6968),
        (23.208, 1.07, None),
        (21.875, 2.0, 1.94595),  # 5
        (93.076, d6, None),
        (INF, d7, None),
        (11.444, 2.98, 1.6935),
        (192.462, 0.23, None),
        (12.87, 3.59, 1.497),  # 10
        (-24.092, 1.15, None),
        (18.402, 0.7, 1.92286),
        (6.589, d13, None),
        (10.85, 2.01, 1.6935),
        (-160.968, d15, None),  # 15
        (INF, 2.0, 1.544),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8564887B2/example-4")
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
