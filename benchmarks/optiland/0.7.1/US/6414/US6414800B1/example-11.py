"""Zoom lens for video cameras, 13 elements, 1 to 7.81 mm, f/2.85 to 2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d20, d27
    1: (0.14, 2.14, 1.56, 0.6760445),
    2: (2.71, 0.68, 1.26, 0.976469),
    3: (3.43, 0.27, 1.82, 0.4133355),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-4.97271, -0.00962198, -0.0242223, 0.0694986, -0.0829702),
}  # fmt: skip


def rows(d5, d12, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (6.527, 0.24, 1.84666),  # 1
        (4.166, 1.07, 1.496999),
        (-64.853, 0.03, None),
        (3.788, 0.63, 1.696797),
        (10.499, d5, None),  # 5
        (8.951, 0.12, 1.804),
        (0.883, 0.37, None),
        (-3.564, 0.11, 1.761821),
        (2.669, 0.09, None),
        (1.834, 0.36, 1.84666),  # 10
        (-2.415, 0.1, 1.772499),
        (8.048, d12, None),
        (INF, 0.25, None),
        (2.836, 0.31, 1.583126),
        (8.475, 0.17, None),  # 15
        (59.197, 0.12, 1.761821),
        (3.125, 0.04, None),
        (2.844, 0.39, 1.48749),
        (-1.93, 0.29, None),
        (INF, d20, None),  # 20
        (7.1, 0.37, 1.603112),
        (-4.356, 0.03, None),
        (2.292, 0.49, 1.48749),
        (-4.041, 0.1, 1.84666),
        (12.432, 0.51, None),  # 25
        (INF, 0.58, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414800B1/example-11")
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
