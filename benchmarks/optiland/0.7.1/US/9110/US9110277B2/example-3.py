"""Projection zoom lens, 9 elements, 14.37 to 17.24 mm, f/1.58 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.71  # no value depends on it

POSITIONS = {  # d2, d6, d8, d16
    1: (7.41, 10.91, 12.04, 1.0),
    2: (7.64, 5.36, 13.08, 4.95),
    3: (7.33, 1.5, 13.8, 8.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -3.4529e-06, -2.1519e-09, 0.0, 0.0),
    4: (0.0, -4.2637e-05, -1.3813e-07, 3.0798e-10, -2.3358e-12),
    15: (-1.0, 9.103e-06, 9.7872e-08, 8.688e-11, -3.0883e-13),
    16: (-20.2023, 1.1758e-06, 1.779e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (63.286, 1.5, 1.51633),  # 1
        (17.588, d2, None),
        (64.947, 2.0, 1.53116),
        (16.122, 14.37, None),
        (47.467, 3.2, 1.80518),  # 5
        (185.065, d6, None),
        (42.687, 3.6, 1.72),
        (-121.438, d8, None),
        (INF, 5.58, None),
        (-22.3, 3.5, 1.51633),  # 10
        (-17.476, 1.2, 1.84666),
        (282.531, 3.57, None),
        (52.195, 5.2, 1.58913),
        (-29.56, 5.29, None),
        (-837.657, 3.4, 1.53116),  # 15
        (-47.831, d16, None),
        (33.336, 4.6, 1.51633),
        (-116.582, 6.0, None),
        (INF, 25.75, 1.5168),
        (INF, 3.35, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9110277B2/example-3")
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
