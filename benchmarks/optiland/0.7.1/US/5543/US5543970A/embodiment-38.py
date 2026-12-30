"""Zoom lens, 9 elements, 6.68 to 50.4 mm, f/1.64 to 1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d20
    1: (24.856, 1.4, 7.0, 6.0, 5.739321),
    2: (12.872, 13.384, 3.95, 9.05, 5.734878),
    3: (1.0, 25.257, 6.835, 6.165, 5.734751),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -4.408e-05, -4.2786e-07, 8.3096e-09, -1.7642e-10, 5.894e-13),
    18: (0.0, 0.00025983, 5.6984e-06, -2.0856e-07, 5.5977e-09, -3.7559e-11),
}  # fmt: skip


def rows(d5, d11, d12, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (52.45, 1.3, 1.84666),  # 1
        (28.316, 5.7, 1.6968),
        (168.43, 0.1, None),
        (30.094, 3.7, 1.72),
        (87.126, d5, None),  # 5
        (79.486, 0.9, 1.7545),
        (8.574, 4.1, None),
        (-97.831, 0.9, 1.6968),
        (15.963, 1.4, None),
        (14.603, 2.7, 1.7985),  # 10
        (34.308, d11, None),
        (INF, d12, None),
        (10.318, 5.5, 1.618),
        (334.622, 1.2, None),
        (82.198, 1.2, 1.8335),  # 15
        (14.841, 1.7, None),
        (11.22, 3.5, 1.60311),
        (-291.531, d18, None),
        (INF, 4.0, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-38")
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
