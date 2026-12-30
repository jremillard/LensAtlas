"""Zoom projection lens, 9 elements, 9.8 to 14.7 mm, f/1.9 to 2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d8, d10, d16
    1: (40.64, 2.36, 2.0),
    2: (26.26, 3.07, 10.65),
    3: (18.39, 3.44, 18.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.49242e-05, -7.37664e-08, 1.29614e-10, -7.16408e-16, 0.0),
    4: (-0.25, 1.55907e-05, -9.02703e-08, -4.24926e-10, 2.60431e-12, -4.55866e-15),
    14: (0.0, 2.00087e-05, 7.51651e-09, 1.15198e-10, -5.53157e-13, 0.0),
}  # fmt: skip


def rows(d8, d10, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (37.656, 2.5, 1.7725),  # 1
        (22.28, 5.48, None),
        (31.994, 3.5, 1.525),
        (17.774, 11.91, None),
        (-108.077, 1.4, 1.7725),  # 5
        (26.062, 5.92, None),
        (37.205, 5.5, 1.68893),
        (-174.613, d8, None),
        (28.861, 3.38, 1.69895),
        (-293.967, d10, None),  # 10
        (INF, 7.91, None),
        (-28.809, 3.5, 1.84666),
        (34.439, 7.71, 1.58913),
        (-53.219, 3.12, None),
        (-196.938, 6.5, 1.497),  # 15
        (-22.34, d16, None),
        (36.014, 6.2, 1.48749),
        (-112.32, 5.0, None),
        (INF, 27.6, 1.5168),
        (INF, 3.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7667898B2/example-5")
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
