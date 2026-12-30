"""Zoom lens, 6 elements, 8.04 to 22.91 mm, f/1.79 to 2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d10, d12
    1: (23.22, 5.2, 1.71, 1.58),
    2: (11.29, 4.91, 2.91, 2.27),
    3: (0.4, 12.25, 6.99, 0.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.000331292, -1.13962e-05, 2.47541e-07, -3.22394e-09, 2.47078e-11, -8.24959e-14),
    2: (0.936, 0.000251032, -7.1257e-06, 7.42959e-08, 0.0, 0.0, 0.0),
    3: (-0.469, -8.90377e-05, -2.70516e-06, 1.3492e-07, -6.48691e-09, 0.0, 0.0),
    4: (0.0, -4.79022e-05, -2.20902e-06, 5.88068e-08, -4.52956e-09, 0.0, 0.0),
    9: (-0.354, -0.000120596, -4.73292e-06, -2.19357e-07, 0.0, 0.0, 0.0),
    10: (0.0, -0.00020208, -1.42932e-05, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.00130109, -2.61566e-05, 1.01606e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-24.536, 0.9, 1.43875),  # 1
        (19.004, d2, None),
        (10.959, 2.4, 1.6935),
        (-86.829, 0.8, None),
        (INF, 0.2, None),  # 5
        (7.563, 2.0, 1.816),
        (11.746, 0.55, 1.92286),
        (5.783, d8, None),
        (8.932, 2.2, 1.59201),
        (28.85, d10, None),  # 10
        (-16.006, 1.0, 1.68893),
        (-19.735, d12, None),
        (INF, 0.74, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.5, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474472B2/example-13")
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
