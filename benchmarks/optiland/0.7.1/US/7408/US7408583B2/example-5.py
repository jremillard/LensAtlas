"""Zoom lens, 11 elements, 4.7 to 18.1 mm, f/2.8 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d12, d19, d25
    1: (1.272, 17.792, 0.5, 2.392, 1.190702),
    2: (2.425, 6.354, 5.652, 7.526, 1.191878),
    3: (1.2, 0.891, 0.5, 19.365, 1.198753),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00064563886, -2.5558214e-05, 5.9377128e-07, -6.1695977e-09),
    6: (0.0, 0.00056044458, -2.5343628e-05, 4.99996e-07, -4.3643694e-09),
    19: (0.0, 0.00090531135, 5.5915513e-05, -9.4268236e-07, 0.0),
    20: (0.0, -0.00065479574, 0.00014758923, -1.0576555e-05, 1.1273233e-07),
    21: (0.0, 0.0012239465, 6.8628623e-05, -4.4116659e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d12, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (32.033, 0.9, 1.85),  # 1
        (9.233, 2.5, None),
        (INF, 9.7, None),
        (INF, d4, None),
        (-65.417, 1.1, 1.522),  # 5
        (9.765, 1.053, None),
        (11.793, 1.5, 1.80518),
        (38.129, d8, None),
        (147.242, 2.004, 1.67),
        (-10.505, 0.01, 1.514),  # 10
        (-10.505, 0.8, 1.84666),
        (-18.332, d12, None),
        (INF, 0.722, None),
        (7.371, 2.439, 1.51823),
        (19.562, 1.25, None),  # 15
        (9.05, 4.9, 1.6398),
        (-6.01, 0.01, 1.514),
        (-6.01, 1.2, 1.80358),
        (5.137, d19, None),
        (-18.506, 2.0, 1.522),  # 20
        (-5.511, 0.6, None),
        (INF, 1.667, 1.5168),
        (INF, 0.5, None),
        (INF, 0.8, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7408583B2/example-5")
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
