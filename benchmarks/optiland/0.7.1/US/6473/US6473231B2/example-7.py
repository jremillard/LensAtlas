"""Zoom lens, 15 elements, 1 to 11.82 mm, f/1.66 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d23, d33
    1: (0.18, 4.87, 1.57, 1.054726),
    2: (3.71, 1.34, 0.83, 1.809232),
    3: (4.71, 0.34, 1.57, 1.064373),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.837349, -0.00462595, -0.000958087, 3.38343e-05),
    23: (15.6127, 0.00287554, 0.000134138, 5.55133e-05),
    24: (0.25342, -0.00212625, 0.000163471, -1.34379e-05),
}  # fmt: skip


def rows(d5, d13, d23, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (9.925, 0.29, 1.84666),  # 1
        (5.595, 1.12, 1.48749),
        (-43.779, 0.04, None),
        (5.26, 0.75, 1.696797),
        (19.736, d5, None),  # 5
        (8.248, 0.18, 1.882997),
        (1.49, 0.64, None),
        (-3.502, 0.14, 1.834807),
        (-108.997, 0.1, None),
        (2.62, 0.58, 1.84666),  # 10
        (-4.432, 0.05, None),
        (-3.132, 0.14, 1.804),
        (4.496, d13, None),
        (INF, 0.96, None),
        (-3.797, 0.27, 1.6779),  # 15
        (5.698, 0.48, 1.761821),
        (-8.672, 0.16, None),
        (9.112, 0.17, 1.84666),
        (4.683, 0.02, None),
        (5.105, 0.43, 1.48749),  # 20
        (-1309.349, 0.16, None),
        (8.305, 0.5, 1.58913),
        (-9.804, d23, None),
        (5.88, 0.59, 1.583126),
        (-10.117, 0.05, None),  # 25
        (5.327, 0.18, 1.84666),
        (2.419, 0.89, 1.48749),
        (-9.512, 0.46, None),
        (INF, 0.32, 1.51633),
        (INF, 0.32, 1.55232),  # 30
        (INF, 0.17, 1.55671),
        (INF, 3.19, 1.58913),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473231B2/example-7")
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
