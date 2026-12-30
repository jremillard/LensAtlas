"""Zoom lens, 6 elements, 6.621 to 19.118 mm, f/3.44 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (12.85, 3.39, 5.08),
    2: (4.04, 3.5, 9.49),
    3: (0.9, 4.15, 13.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.069, 0.000982367, 6.13229e-06, 4.16082e-07, -1.47859e-09),
    6: (-1.111, 0.00136092, 2.4684e-05, 1.69262e-06, -1.1642e-07),
    9: (0.0, 0.0035331, 0.000264589, 2.99098e-05, 2.87001e-06),
    10: (0.0, -0.000273474, 2.44609e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (23.249, 1.0, 1.8061),  # 1
        (4.545, 1.68, None),
        (6.745, 1.62, 2.00069),
        (10.0, d4, None),
        (INF, -0.5, None),  # 5
        (4.591, 1.98, 1.8061),
        (50.0, 0.55, 1.74),
        (3.147, 1.75, 1.58313),
        (8.3, d9, None),
        (11.436, 1.2, 1.52511),  # 10
        (85.514, d11, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471459B2/example-17")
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
