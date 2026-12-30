"""Zoom lens, 8 elements, 2.635 to 7.62 mm, f/2.31 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.13  # no value depends on it

POSITIONS = {  # d6, d14
    1: (9.05, 0.6),
    2: (3.73, 3.5),
    3: (0.6, 8.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00263379, -2.53552e-05, -9.03111e-06, -3.56959e-08),
    8: (0.0, -0.0012832, -2.03529e-05, -6.7696e-07, -1.22132e-08),
    15: (0.0, -0.00123704, 0.000172577, -2.38467e-05, 1.22142e-06),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (12.619, 0.57, 1.6968),  # 1
        (4.093, 2.07, None),
        (15.51, 0.42, 1.7859),
        (4.063, 1.5, None),
        (8.342, 1.27, 1.80518),  # 5
        (61.897, d6, None),
        (INF, 0.42, None),
        (5.236, 2.36, 1.60311),
        (-11.121, 0.3, None),
        (5.726, 2.08, 1.61272),  # 10
        (-6.055, 0.3, 1.74077),
        (2.955, 2.06, None),
        (9.461, 0.61, 1.60342),
        (10391.82, d14, None),
        (6.809, 1.07, 1.56384),  # 15
        (-29.066, 2.38, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6614599B1/example-11")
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
