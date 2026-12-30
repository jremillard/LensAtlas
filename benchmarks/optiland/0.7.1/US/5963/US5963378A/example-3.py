"""Zoom lens, 12 elements, 1 to 8 mm, f/1.65 to 1.66. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d15, d22, d25
    1: (0.17, 5.29, 2.25, 0.68, 0.2377229),
    2: (4.1, 1.36, 1.9, 1.03, 0.2384085),
    3: (5.2, 0.25, 2.25, 0.68, 0.2413889),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.480199, 0.00100274, -0.000999663, -0.000109035, 0.000194716),
}  # fmt: skip


def rows(d5, d11, d15, d22, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (9.761, 0.31, 1.805181),  # 1
        (5.256, 0.92, 1.603112),
        (57.424, 0.03, None),
        (5.401, 0.56, 1.696797),
        (14.08, d5, None),  # 5
        (6.645, 0.15, 1.882997),
        (1.421, 0.59, None),
        (-7.409, 0.14, 1.696797),
        (3.189, 0.17, None),
        (2.673, 0.42, 1.846659),  # 10
        (19.595, d11, None),
        (INF, 0.25, None),
        (16.35, 0.15, 1.804),
        (1.864, 0.64, 1.60342),
        (-5.938, d15, None),  # 15
        (-90.332, 0.42, 1.48749),
        (-4.286, 0.03, None),
        (8.585, 0.17, 1.805181),
        (2.707, 0.58, 1.48749),
        (-19.125, 0.03, None),  # 20
        (3.893, 0.54, 1.48749),
        (-5.134, d22, None),
        (INF, 0.42, 1.51633),
        (INF, 3.39, 1.60342),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5963378A/example-3")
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
