"""Zoom lens, 9 elements, 3.1 to 7.99 mm, f/1.35 to 1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d17
    1: (15.39, 5.47, 0.86),
    2: (5.34, 3.27, 3.21),
    3: (0.5, 0.5, 7.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.000310073, -2.90664e-07, -3.26296e-09, -3.3017e-10),
    10: (0.0, 0.00049948, 6.47974e-07, 1.03739e-08, 1.02358e-09),
    17: (0.0, 4.37463e-05, 4.57821e-06, -1.26918e-07, 2.53399e-09),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (25.087, 0.85, 1.816),  # 1
        (10.35, 3.32, None),
        (61.431, 0.8, 1.43875),
        (7.23, 4.52, None),
        (-14.545, 0.8, 1.43875),  # 5
        (12.935, 6.0, 1.801),
        (403.897, d7, None),
        (INF, d8, None),
        (7.343, 4.5, 1.497),
        (-13.06, 0.3, None),  # 10
        (161.361, 0.8, 1.757),
        (7.638, 0.6, None),
        (9.259, 3.5, 1.59522),
        (-10.043, 0.31, None),
        (-12.877, 0.8, 1.6134),  # 15
        (5.281, 4.5, 1.59522),
        (-19.943, d17, None),
        (INF, 2.78, 1.51633),
        (INF, 3.4, None),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9880375B2/lens-table-4")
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
