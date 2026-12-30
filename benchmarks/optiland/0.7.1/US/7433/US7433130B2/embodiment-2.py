"""Zoom projection lens, 11 elements, 16.68 to 24.7 mm, f/2.2 to 2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.83  # no value depends on it

POSITIONS = {  # d6, d8, d11, d14, d19, d24
    1: (41.37, 21.63, 13.38, 2.27, 0.74, 12.69413),
    2: (12.69, 22.91, 18.18, 3.34, 22.28, 12.68382),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 5.386e-06, -1.11e-07, 1.003e-09, -5.566e-12, 1.157e-14),
    4: (-4.329, 5.179e-06, -1.528e-07, 9.511e-10, -4.889e-12, 9.829e-15),
}  # fmt: skip


def rows(d6, d8, d11, d14, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (29.87, 1.6, 1.744),  # 1
        (16.0, 9.23, None),
        (-67.74, 2.5, 1.58313),
        (26.29, 16.7, None),
        (338.39, 4.93, 1.62588),  # 5
        (-51.79, d6, None),
        (57.72, 3.88, 1.48749),
        (-221.38, d8, None),
        (29.44, 2.56, 1.60342),
        (58.34, 2.72, None),  # 10
        (INF, d11, None),
        (405.52, 1.0, 1.834),
        (16.59, 5.56, 1.48749),
        (-28.18, d14, None),
        (-18.22, 1.1, 1.834),  # 15
        (40.47, 4.47, 1.48749),
        (-36.32, 0.15, None),
        (86.52, 7.62, 1.48749),
        (-21.6, d19, None),
        (141.41, 2.59, 1.80518),  # 20
        (-117.7, 2.2, None),
        (INF, 27.24, 1.51633),
        (INF, 18.0, 1.80518),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7433130B2/embodiment-2")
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
print(json.dumps(out))
