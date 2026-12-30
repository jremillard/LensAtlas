"""Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d16
    1: (16.611, 1.0),
    2: (10.701, 3.725),
    3: (5.775, 6.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.2813e-05, 0.0, 0.0, 0.0),
    4: (-0.157, -5.6884e-05, -1.5082e-07, 4.6246e-10, -2.6102e-12),
    10: (-7.4112, 4.026e-05, -1.1765e-06, 5.8088e-09, 0.0),
    11: (0.0, 0.00013009, -1.0703e-06, 5.1539e-09, 0.0),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (69.448, 1.8, 1.7432),  # 1
        (20.351, 2.0, None),
        (25.0, 2.2, 1.53116),
        (14.793, 11.499, None),
        (36.861, 3.0, 1.7552),  # 5
        (83.782, d6, None),
        (21.576, 4.6, 1.697),
        (1225.821, 8.025, None),
        (INF, 3.6, None),
        (-29.533, 1.3, 1.83441),  # 10
        (864.058, 2.281, None),
        (-16.99, 1.0, 1.74),
        (40.805, 6.2, 1.59522),
        (-19.406, 0.2, None),
        (139.432, 7.0, 1.62041),  # 15
        (-23.349, d16, None),
        (46.927, 3.6, 1.56384),
        (-375.789, 6.0, None),
        (INF, 25.75, 1.5168),
        (INF, 3.35, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10156708B2/example-1")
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
