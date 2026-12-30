"""Zoom lens, 12 elements, 1 to 12.01 mm, f/1.8 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d18, d25
    1: (0.18, 4.03, 1.66, 0.4022343),
    2: (2.56, 1.65, 0.63, 1.437138),
    3: (3.95, 0.26, 1.42, 0.6548938),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.432, -0.02274, -0.002665, -0.0002484, 0.0001433),
}  # fmt: skip


def rows(d5, d11, d18, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (9.584, 0.255, 1.84666),  # 1
        (4.918, 1.139, 1.60311),
        (-43.318, 0.039, None),
        (4.096, 0.599, 1.713),
        (10.014, d5, None),  # 5
        (6.188, 0.117, 1.883),
        (1.209, 0.52, None),
        (-2.22, 0.117, 1.7725),
        (2.22, 0.15, None),
        (2.646, 0.353, 1.84666),  # 10
        (-11.64, d11, None),
        (INF, 0.216, None),
        (2.915, 0.613, 1.58313),
        (-8.355, 0.029, None),
        (2.695, 0.458, 1.63854),  # 15
        (-24.147, 0.123, None),
        (6.138, 0.137, 1.72825),
        (1.714, d18, None),
        (2.55, 0.117, 1.80518),
        (1.424, 0.53, 1.51633),  # 20
        (-14.796, 0.029, None),
        (5.917, 0.235, 1.51633),
        (-31.294, 0.589, None),
        (INF, 0.982, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5612825A/example-1")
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
