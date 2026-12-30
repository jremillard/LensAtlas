"""Viewfinder, 8 elements, angular magnification 0.373 to 1.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (24.2, 24.06),
    2: (12.14, 58.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.000719, 2.723e-05, -2.018e-06, 5.503e-08),
    15: (0.0, -0.0001049, 4.284e-06, -3.069e-08, -2.786e-09),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-100.0, 3.5, 1.50137),  # 1
        (-10.55, 0.5, None),
        (16.53, 4.0, 1.50137),
        (-11.23, 13.0, None),
        (10.55, 3.5, 1.50137),  # 5
        (100.0, d6, None),
        (8.85, 4.5, 1.49171),
        (-10.95, 2.5, None),
        (-56.59, 2.0, 1.80518),
        (8.8, 3.3, None),  # 10
        (3279.75, 3.5, 1.49171),
        (-9.99, d12, None),
        (18.34, 3.0, 1.49171),
        (INF, 28.8, None),
        (30.07, 3.5, 1.49171),  # 15
        (-32.15, 16.0, None),
        (INF, 0.0, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055868A/example-8")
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
print(json.dumps(out))
