"""Zoom projection lens, 21.9 to 26.0 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d11, d19
    1: (2.34, 10.83, 22.03, 0.55),
    2: (1.93, 0.55, 23.98, 9.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8094, -3.47e-06, 4.374e-09, -4.127e-11, 1.016e-13, -1.261e-17),
    18: (-1800.0, -6.56e-06, -1.646e-08, -9.565e-12, -5.385e-14, 6.152e-16),
    19: (-0.7891, 2.95e-06, -2.533e-09, 1.13e-11, -7.88e-14, 7.862e-16),
}  # fmt: skip


def rows(d7, d9, d11, d19):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (101.512, 1.65, 1.705),  # 1
        (19.804, 0.05, 1.526),
        (17.00102, 10.59, None),
        (-29.44, 1.5, 1.605),
        (267.824, 0.94, None),  # 5
        (-218.285, 3.74, 1.839),
        (-47.624, d7, None),
        (71.04, 3.49, 1.81),
        (-336.75, d9, None),
        (38.913, 5.16, 1.625),  # 10
        (-192.889, d11, None),
        (-36.254, 1.0, 1.839),
        (-65.805, 3.38, None),
        (-21.625, 1.25, 1.812),
        (499.75, 0.15, None),  # 15
        (48.671, 9.27, 1.489),
        (-24.239, 0.15, None),
        (515.19835, 4.58, 1.532),
        (-41.80602, d19, None),
        (59.309, 4.33, 1.661),  # 20
        (-192.852, 1.45, None),
        (INF, 41.5, 1.625),
        (INF, 2.6, 1.518),
        (INF, 6.612946, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6816320B2/example-1")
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
print(json.dumps(out))
