"""Zoom projection lens, 10 elements, 10.5 to 15.75 mm, f/1.7 to 1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.52  # no value depends on it

POSITIONS = {  # d9, d11, d17
    1: (29.54, 13.63, 2.0),
    2: (13.94, 14.97, 8.09),
    3: (2.04, 15.77, 15.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.40494e-05, -6.59334e-08, 1.4103e-10, 0.0, 0.0),
    4: (-0.25, 1.82953e-05, -1.34766e-07, 9.16696e-11, 9.86582e-13, -2.90147e-15),
    15: (0.0, 2.01135e-05, 5.09953e-08, 7.01795e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d11, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (40.0534, 2.5, 1.84666),  # 1
        (21.5737, 3.73, None),
        (27.9932, 3.5, 1.525),
        (17.4959, 12.05, None),
        (-84.8693, 5.0, 1.80518),  # 5
        (-36.5323, 1.4, 1.7725),
        (38.4181, 7.73, None),
        (58.1366, 4.2, 1.72825),
        (-141.5899, d9, None),
        (43.7732, 2.83, 1.80611),  # 10
        (-1599.2561, d11, None),
        (INF, 11.25, None),
        (-19.8628, 1.54, 1.72825),
        (42.2431, 5.5, 1.58913),
        (-32.9038, 1.55, None),  # 15
        (107.2589, 7.0, 1.497),
        (-20.598, d17, None),
        (38.908, 3.92, 1.497),
        (-1000.0, 5.0, None),
        (INF, 27.6, 1.5168),  # 20
        (INF, 3.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7667898B2/example-1")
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
