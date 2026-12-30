"""Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d5, d7, d11
    1: (4.56, 0.39, 0.8, 0.510841),
    2: (2.24, 0.47, 3.04, 0.445883),
    3: (0.22, 0.94, 4.59, 0.408863),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000572036, 0.000900099, -5.48955e-05),
    2: (0.0, -0.00197082, 0.000963123, 0.000139941),
    4: (-1.332, -0.00168761, -3.42873e-05, -0.00191821),
    5: (0.0, 0.0162582, -0.00671707, -0.000190345),
    7: (-0.808, 0.00689314, 0.0212931, -0.0048631),
    9: (-4.68, -0.00868046, -0.000193553, 1.87597e-05),
}  # fmt: skip


def rows(d2, d5, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-6.428, 0.5, 1.52542),  # 1
        (5.853, d2, None),
        (INF, -0.02, None),
        (2.319, 1.31, 1.58313),
        (-3.417, d5, None),  # 5
        (13.426, 0.5, 1.60687),
        (1.748, d7, None),
        (-9.086, 1.04, 1.52542),
        (-3.678, 2.43, None),
        (INF, 0.5, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227697B2/example-3")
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
