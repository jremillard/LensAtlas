"""Zoom lens, 10 elements, 1 to 11.35 mm, f/1.85 to 2.85. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d15, d22
    1: (0.16, 3.66, 1.86, 0.8843256),
    2: (2.66, 0.53, 0.57, 2.819687),
    3: (3.73, 0.24, 1.5, 1.124833),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.7e-09, -0.0125039, -0.000233316, 3.74479e-05, -4.44092e-07),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (7.963, 0.24, 1.84666),  # 1
        (4.124, 0.26, None),
        (7.495, 0.54, 1.6968),
        (46.556, 0.04, None),
        (3.721, 0.92, 1.6968),  # 5
        (1061.444, d6, None),
        (28.012, 0.16, 1.7725),
        (1.114, 0.51, None),
        (-2.986, 0.14, 1.72),
        (2.561, 0.2, None),  # 10
        (2.656, 0.49, 1.84666),
        (25.461, d12, None),
        (INF, 0.31, None),
        (5.414, 0.71, 1.58313),
        (-3.525, d15, None),  # 15
        (7.565, 0.16, 1.84666),
        (2.247, 0.69, 1.51633),
        (-4.794, 0.2, None),
        (-179.888, 0.39, 1.51633),
        (-4.091, 1.02, None),  # 20
        (INF, 1.02, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-13")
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
