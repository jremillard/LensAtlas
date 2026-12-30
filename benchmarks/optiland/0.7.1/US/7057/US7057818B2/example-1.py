"""Zoom lens, 12 elements, 5.88 to 56.67 mm, f/2.88 to 3.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d12, d20, d23, d25
    1: (0.8, 24.21, 7.12, 2.2, 6.978407),
    2: (17.9, 5.54, 5.73, 7.13, 6.981261),
    3: (23.44, 1.82, 10.23, 2.09, 6.98138),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-0.0494686, -4.21914e-05, -6.13948e-05, -3.56069e-05, 9.11922e-06, -1.33166e-06, 9.24308e-08, 0.0, -8.07801e-10),
    15: (125.0, 7e-06, -1.4e-05, 5.5e-06, -6e-07, 4.5e-09, 1.1e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (56.279, 1.2, 1.84666),  # 1
        (28.538, 4.1, 1.48749),
        (-169.292, 0.2, None),
        (24.791, 2.8, 1.772499),
        (72.843, d5, None),  # 5
        (42.549, 0.7, 1.834),
        (6.546, 3.19, None),
        (-19.214, 0.6, 1.806098),
        (38.463, 0.66, None),
        (15.807, 2.5, 1.84666),  # 10
        (-21.435, 0.6, 1.772499),
        (85.662, d12, None),
        (INF, 1.4, None),
        (9.497, 2.6, 1.583126),
        (-241.418, 2.16, None),  # 15
        (15.564, 0.6, 1.84666),
        (8.552, 0.82, None),
        (54.419, 1.4, 1.48749),
        (-35.119, 1.11, None),
        (INF, d20, None),  # 20
        (17.183, 2.6, 1.696797),
        (-17.183, 0.6, 1.84666),
        (-76.154, d23, None),
        (INF, 2.2, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7057818B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
