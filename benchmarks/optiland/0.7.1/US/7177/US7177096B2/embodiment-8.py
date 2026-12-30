"""Zoom lens, 5 elements, 4.60 to 13.80 mm, f/3.5 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (8.37, 5.1, 1.350715),
    2: (4.21, 6.92, 1.358643),
    3: (0.29, 12.08, 1.366479),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00045858, -0.00011575, 4.328e-06),
    4: (0.0, -0.00061915, -0.00012546, 0.0),
    6: (0.0, -0.00020734, -3.1329e-05, 0.0),
    9: (0.0, 0.0087631, 0.0016974, 2.2e-05),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 0.5, 1.883),  # 1
        (3.952, 1.15, None),
        (9.514, 0.87, 1.84666),
        (219.244, d4, None),
        (INF, 0.2, None),  # 5
        (3.595, 0.99, 1.834),
        (125.0, 1.24, 1.83392),
        (2.946, 1.6, 1.58636),
        (17.684, d9, None),
        (INF, 0.9, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7177096B2/embodiment-8")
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
