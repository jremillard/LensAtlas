"""Zoom lens, 10 elements, 1 to 12.42 mm, f/1.85 to 2.6. Optiland 0.7.1.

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
    1: (0.17, 4.46, 1.9, 0.9189),
    2: (3.37, 0.53, 0.91, 2.639854),
    3: (4.74, 0.26, 1.57, 0.885477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.95243e-09, -0.0068774, -0.000587727, -2.90151e-05, -5.62248e-06),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (12.706, 0.26, 1.84666),  # 1
        (5.714, 0.32, None),
        (9.95, 0.74, 1.6968),
        (-132.678, 0.04, None),
        (4.723, 0.98, 1.6968),  # 5
        (91.165, d6, None),
        (12.228, 0.17, 1.7725),
        (1.477, 0.57, None),
        (-3.491, 0.15, 1.72),
        (2.001, 0.22, None),  # 10
        (2.48, 0.52, 1.84666),
        (15.996, d12, None),
        (INF, 0.33, None),
        (5.325, 0.76, 1.58313),
        (-6.105, d15, None),  # 15
        (3.998, 0.17, 1.84666),
        (1.916, 0.74, 1.51633),
        (-6.045, 0.22, None),
        (-614.015, 0.41, 1.51633),
        (-4.554, 1.09, None),  # 20
        (INF, 1.09, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754346A/example-4")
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
