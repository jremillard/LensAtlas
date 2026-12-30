"""Zoom lens, 7 elements, 5.91 to 17.4 mm, f/2.95 to 5.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12
    1: (16.74, 4.67),
    2: (7.65, 9.03),
    3: (2.3, 16.58),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.3493, -0.000232, -6.88e-07, -2.23e-07),
    8: (-5.3144, 0.00024, -1.49e-05, 3.16e-07),
    13: (-5.0585, -0.000299, 6.48e-06, -1.67e-07),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (49.156, 0.8, 1.8061),  # 1
        (9.535, 1.02, None),
        (11.568, 1.0, 1.50903),
        (5.4955, 2.41, None),
        (9.374, 2.09, 1.7847),  # 5
        (17.352, d6, None),
        (INF, 0.8, None),
        (9.7713, 2.39, 1.50903),
        (-11.63, 0.2, None),
        (4.376, 2.04, 1.48749),  # 10
        (8.807, 0.8, 1.84666),
        (3.473, d12, None),
        (113.0388, 2.1, 1.50903),
        (-11.568, 2.58, None),
        (INF, 0.96, 1.54771),  # 15
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206138B2/example-5")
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
