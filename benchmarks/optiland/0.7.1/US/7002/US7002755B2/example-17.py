"""Zoom lens, 5 elements, 5.936 to 22.985 mm, f/2.78 to 5.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (21.73, 9.91),
    2: (8.89, 15.14),
    3: (2.2, 25.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.361, -9.89818e-05, -3.06132e-11, -1.51826e-07, 2.278e-12),
    6: (-1.662, 0.000933564, 5.03483e-07, 1.84834e-07, 4.02667e-10),
    9: (0.0, 0.000783696, 2.51279e-05, -3.63478e-08, 1.1958e-07),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (35.76, 1.2, 1.788),  # 1
        (5.628, 3.64, None),
        (10.133, 2.2, 1.84666),
        (15.141, d4, None),
        (INF, -0.95, None),  # 5
        (5.632, 3.3, 1.58313),
        (6.219, 0.8, 1.84666),
        (4.0, 3.45, 1.51633),
        (-45.099, d9, None),
        (INF, 0.96, 1.54771),  # 10
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7002755B2/example-17")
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
