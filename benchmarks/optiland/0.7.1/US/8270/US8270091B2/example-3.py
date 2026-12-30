"""Projection lens with variable focal length, 7 elements, 1 mm, f/2.05. Optiland 0.7.1.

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

POSITIONS = {  # d2, d7, d17
    1: (1.089, 0.107, 0.000827373),
    2: (0.612, 0.395, 0.001405263),
    3: (1.07, 0.107, 0.0007969303),
    4: (0.593, 0.395, 0.001361505),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.28006, -0.50833, 0.62232, -0.54927, -0.19961, 1.191, -1.1188, 0.34251),
    2: (0.0, 0.30086, -0.56231, 0.41603, -0.22972, -0.33204, 0.28901, 0.48068, -0.55007),
}  # fmt: skip


def rows(d2, d7, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-6.981, 0.087, 1.497),  # 1
        (1.018, d2, None),
        (2.452, 0.294, 1.804),
        (-7.695, 1.168, None),
        (INF, 0.693, None),  # 5
        (4.591, 0.126, 1.7292),
        (-2.206, d7, None),
        (-1.011, 0.054, 1.8467),
        (3.836, 0.107, None),
        (-1.445, 0.307, 1.7292),  # 10
        (-1.226, 0.197, None),
        (28.093, 0.31, 1.755),
        (-1.575, 0.011, None),
        (2.076, 0.247, 1.603),
        (94.059, 0.68, None),  # 15
        (INF, 1.206, 1.5163),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270091B2/example-3")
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
