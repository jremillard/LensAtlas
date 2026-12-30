"""Zoom lens, 14 elements, 9.172 to 35.299 mm, f/2 to 2.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d26, d32
    1: (1.18, 29.73, 12.41, 6.77, 5.81, 1.235911),
    2: (18.24, 12.67, 9.05, 7.11, 8.82, 1.243495),
    3: (28.42, 2.5, 2.67, 9.47, 12.85, 1.234631),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.3998e-05, -3.59212e-08, 2.09088e-10, -1.47843e-12),
    26: (0.0, 6.50753e-06, -7.11091e-09, 8.54427e-11, -9.41415e-13),
}  # fmt: skip


def rows(d5, d12, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (95.862, 2.5, 1.84666),  # 1
        (58.673, 7.09, 1.618),
        (1197.278, 0.2, None),
        (44.543, 5.59, 1.60311),
        (111.982, d5, None),  # 5
        (83.735, 1.85, 1.757),
        (12.683, 6.33, None),
        (-443.913, 1.3, 1.84666),
        (40.535, 2.99, None),
        (-91.243, 1.2, 1.48749),  # 10
        (18.95, 4.23, 1.80518),
        (-716.067, d12, None),
        (INF, d13, None),
        (40.253, 2.1, 1.84666),
        (126.102, 2.34, None),  # 15
        (18.77, 3.0, 1.6935),
        (-352.754, 0.15, None),
        (29.237, 1.12, 1.80518),
        (14.039, d19, None),
        (-12.238, 1.1, 1.80518),  # 20
        (-39.65, 3.29, 1.618),
        (-13.82, 0.15, None),
        (66.972, 3.28, 1.497),
        (-39.739, 0.15, None),
        (85.005, 2.7, 1.6935),  # 25
        (-90.004, d26, None),
        (INF, 17.0, 1.51633),
        (INF, 1.0, None),
        (INF, 1.6, 1.54771),
        (INF, 1.0, None),  # 30
        (INF, 0.75, 1.523),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414799B1/example-7")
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
