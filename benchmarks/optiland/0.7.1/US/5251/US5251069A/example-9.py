"""Zoom lens, 12 elements, 8 to 48 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 15
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d11, d13, d23
    1: (1.0, 29.08, 1.0, 4.047449),
    2: (18.15, 2.42, 10.51, 4.048367),
    3: (28.09, 1.99, 1.0, 4.046287),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-1.1902, -0.00034344375, -2.1543063e-05, 8.7141406e-08, -4.7653125e-08),
    23: (2.0351, -0.00039248625, 1.6765094e-05, -3.6826641e-06, 4.7951758e-08),
}  # fmt: skip


def rows(d5, d11, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (76.224, 1.0, 1.80518),  # 1
        (36.696, 7.0, 1.62041),
        (-824.046, 0.1, None),
        (29.356, 4.7, 1.6583),
        (63.288, d5, None),  # 5
        (62.941, 1.0, 1.7725),
        (8.965, 4.06, None),
        (-37.332, 1.0, 1.7725),
        (26.689, 0.0, None),
        (16.973, 2.8, 1.80518),  # 10
        (4316.651, d11, None),
        (-15.738, 2.0, 1.80518),
        (-21.661, d13, None),
        (23.378, 3.0, 1.804),
        (-36.426, 9.59, None),  # 15
        (-9.856, 1.0, 1.80518),
        (63.901, 0.0, None),
        (39.059, 3.0, 1.7725),
        (-18.435, 0.92, None),
        (17.066, 3.0, 1.6968),  # 20
        (-876.505, 10.7, None),
        (10.515, 2.0, 1.49176),
        (14.299, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-9")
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
