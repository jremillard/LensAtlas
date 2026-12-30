"""Zoom lens, 6 elements, 8.16 to 23.519 mm, f/2.8 to 5.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (18.94, 8.4, 4.07),
    2: (8.85, 12.43, 4.79),
    3: (2.66, 24.75, 3.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.629, -3.38899e-05, 3.12452e-06, -1.21401e-07, 1.36173e-09),
    6: (0.0, -0.000378307, -8.54823e-06, -3.2615e-07, -1.05875e-08),
    7: (0.0, -5.94059e-05, -8.00131e-06, -2.99719e-07, -4.82349e-09),
    12: (0.0, 8.69257e-05, -2.8413e-06, 4.77586e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (318.32, 1.2, 1.76802),  # 1
        (6.577, 1.82, None),
        (11.349, 2.42, 2.082),
        (25.614, d4, None),
        (INF, 0.2, None),  # 5
        (9.567, 2.4, 1.58313),
        (-24.132, 0.1, None),
        (12.907, 2.31, 1.7725),
        (-8.977, 0.7, 1.64769),
        (5.412, d10, None),  # 10
        (15.888, 1.74, 1.58313),
        (-94.482, d12, None),
        (INF, 0.86, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.43, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7277233B2/example-4")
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
