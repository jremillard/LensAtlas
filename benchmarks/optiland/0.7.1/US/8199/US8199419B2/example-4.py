"""Projection lens with variable focal length, 7 elements, 1 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d7, d13, d17
    1: (1.726, 0.133, 0.076, 0.001582239),
    2: (1.246, 0.319, 0.37, 0.00171567),
    3: (1.726, 0.119, 0.09, 0.001555462),
    4: (1.246, 0.3, 0.389, 0.001467123),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.041975, 0.17138, -0.12254, -0.26551, 0.076985, 0.58373, -0.63763, 0.20206),
    2: (0.0, 0.055966, 0.11941, -0.28023, 0.1348, -0.28184, 0.057547, 0.36861, -0.31856),
}  # fmt: skip


def rows(d2, d7, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-12.726, 0.096, 1.497),  # 1
        (1.04, d2, None),
        (3.34, 0.225, 1.804),
        (-5.937, 0.807, None),
        (INF, 0.954, None),  # 5
        (63.755, 0.126, 1.7725),
        (-2.139, d7, None),
        (-1.079, 0.06, 1.8467),
        (8.849, 0.064, None),
        (-1.613, 0.329, 1.804),  # 10
        (-1.276, 0.268, None),
        (-33.242, 0.251, 1.497),
        (-1.535, d13, None),
        (2.434, 0.229, 1.7292),
        (-14.462, 0.764, None),  # 15
        (INF, 1.327, 1.5163),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8199419B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
