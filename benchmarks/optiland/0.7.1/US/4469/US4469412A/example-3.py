"""Zoom lens, 8 elements, 1 to 1.893 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16
    1: (1.184, 1.089505),
    2: (0.497, 1.307624),
    3: (0.036, 1.583584),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.133, -0.0469, 1.7, -0.249),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (5.734, 0.069, 1.6223),  # 1
        (0.655, 0.203, None),
        (1.934, 0.078, 1.49171),
        (1.786, 0.003, None),
        (0.922, 0.092, 1.68893),  # 5
        (1.636, d6, None),
        (1.292, 0.076, 1.6968),
        (-6.777, 0.003, None),
        (0.655, 0.073, 1.60311),
        (1.249, 0.095, None),  # 10
        (0.636, 0.078, 1.51633),
        (1.989, 0.038, None),
        (7.967, 0.069, 1.80518),
        (0.456, 0.188, None),
        (8.7, 0.058, 1.72825),  # 15
        (-1.482, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4469412A/example-3")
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
