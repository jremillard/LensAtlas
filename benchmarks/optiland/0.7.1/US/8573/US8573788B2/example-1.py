"""Projection lens, 14 elements, 12.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.52e-06, -5.32e-10, 4.87e-13, -5.77e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (81.676, 5.95, 1.7725),  # 1
    (30.467, 25.19, None),
    (53.84, 2.5, 1.7725),
    (25.982, 12.23, None),
    (-28.973, 2.9, 1.497),  # 5
    (123.759, 11.53, None),
    (INF, 8.5, 1.72047),
    (-25.985, 2.05, 1.8081),
    (-55.782, 3.79, None),
    (205.639, 6.95, 1.72825),  # 10
    (-45.047, 2.5, 1.72825),
    (-132.769, 42.34, None),
    (INF, 19.31, None),
    (158.961, 3.85, 1.48749),
    (-79.516, 1.91, None),  # 15
    (-321.443, 2.0, 1.83481),
    (21.124, 7.45, 1.48749),
    (-46.82, 2.0, None),
    (153.948, 7.25, 1.48749),
    (-19.99, 2.0, 1.83481),  # 20
    (-200.567, 2.0, None),
    (222.965, 9.15, 1.497),
    (-26.49, 2.0, None),
    (-152.455, 3.65, 1.8081),
    (-63.113, 3.1, None),  # 25
    (INF, 44.02, 1.51633),
    (INF, 21.0, 1.80518),
    (INF, 8.193079, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8573788B2/example-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
