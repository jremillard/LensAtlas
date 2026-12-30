"""Projection zoom lens, 12 elements, 18.21 to 29.09 mm, f/1.54 to 1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.91  # no value depends on it

POSITIONS = {  # d6, d8, d10, d13, d15, d20
    1: (9.255, 18.599, 18.257, 0.812, 7.592, 0.6),
    2: (4.778, 0.8, 16.63, 9.309, 8.131, 15.467),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.418, 3.1408e-05, -6.78274e-08, 1.16325e-10, -9.77494e-14, 2.32908e-17, 4.63067e-20),
    2: (1.815, 4.47351e-05, -7.59778e-08, 1.04449e-10, 2.30225e-14, -1.879378e-16, 2.314668e-19),
    14: (0.0, -0.000111723, 7.94284e-07, -4.14253e-09, 1.05108e-11, -4.04307e-15, 0.0),
    15: (0.0, -0.000122865, 8.72687e-07, -4.3741e-09, 2.55171e-12, 7.5857e-14, -2.30035e-16),
}  # fmt: skip


def rows(d6, d8, d10, d13, d15, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-41.54, 3.5, 1.5311),  # 1
        (-42.42, 0.3, None),
        (93.65, 1.6, 1.48749),
        (21.12, 10.012, None),
        (-40.3, 1.2, 1.497),  # 5
        (50.68, d6, None),
        (132.1, 3.8, 1.834),
        (-110.34, d8, None),
        (48.078, 4.33, 1.6935),
        (INF, d10, None),  # 10
        (40.64, 8.8, 1.48749),
        (-27.26, 1.3, 1.834),
        (-40.2, d13, None),
        (46.54, 1.7, 1.68948),
        (19.13, d15, None),  # 15
        (-19.7, 1.1, 1.8061),
        (87.9, 7.5, 1.48749),
        (-23.4, 0.17, None),
        (198.27, 7.5, 1.6935),
        (-33.06, d20, None),  # 20
        (41.2, 5.0, 1.7432),
        (159.7, 5.0, None),
        (INF, 26.0, 1.5168),
        (INF, 9.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11435565B2/example-1")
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
