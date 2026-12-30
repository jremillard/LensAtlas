"""Zoom projection lens, 4 elements, 21.1343 to 23.0025 mm, f/2.64 to 2.75. Optiland 0.7.1.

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

POSITIONS = {  # d2, d8
    1: (29.91543, 25.432),
    2: (27.527784, 26.074),
    3: (25.723793, 26.602),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.20743, -7.25e-05, -2.38e-07, 2.51e-09, -5.24e-12, -1.97e-14, 1.13e-16, -1.53e-19),
    2: (-0.75808, -0.00018, -7.23e-07, 4.68e-09, 4.5e-11, -8.74e-13, 4.77e-15, -9.42e-18),
    7: (-16.211, 0.000109, -3.25e-08, 5.79e-08, -1.16e-09, 1.08e-11, 0.0, 0.0),
    8: (-5.26565, -0.00014, 2.42e-06, -7.46e-11, 1.44e-12, 4.69e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (13.85, 4.87, 1.52467),  # 1
        (7.46, d2, None),
        (19.74, 4.0, 1.772499),
        (INF, 10.38, None),
        (-12.26, 0.6, 1.846659),  # 5
        (64.27, 0.24, None),
        (28.0, 6.05, 1.80191),
        (-14.25, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8520315B2/example-1")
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
