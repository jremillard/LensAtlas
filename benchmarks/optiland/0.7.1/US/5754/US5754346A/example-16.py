"""Zoom lens, 10 elements, 1 to 12.24 mm, f/1.85 to 2.14. Optiland 0.7.1.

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
    1: (0.21, 4.76, 1.99, 0.94376),
    2: (2.92, 2.05, 1.17, 1.768993),
    3: (4.73, 0.25, 1.84, 1.103994),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (9.17642e-09, -0.00687167, -0.000170574, 1.5078e-05, -4.76785e-07),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (15.098, 0.26, 1.84666),  # 1
        (6.431, 0.38, None),
        (9.797, 0.97, 1.6968),
        (-60.897, 0.04, None),
        (5.005, 1.07, 1.6968),  # 5
        (44.229, d6, None),
        (30.804, 0.17, 1.7725),
        (1.32, 0.62, None),
        (-4.992, 0.15, 1.72),
        (3.861, 0.21, None),  # 10
        (2.779, 0.47, 1.84666),
        (7.241, d12, None),
        (INF, 0.32, None),
        (5.014, 0.75, 1.58313),
        (-7.588, d15, None),  # 15
        (3.691, 0.17, 1.84666),
        (1.966, 0.75, 1.51633),
        (-4.661, 0.03, None),
        (23.221, 0.54, 1.51633),
        (-12.813, 1.07, None),  # 20
        (INF, 1.07, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754346A/example-16")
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
