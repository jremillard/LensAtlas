"""Zoom lens, 4 elements, 6.004 to 17.94 mm, f/3.04 to 5.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (13.2974, 9.4288),
    2: (4.5198, 14.4655),
    3: (1.6, 19.5101),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.0001459, 0.0),
    2: (0.0, -0.00065163, 4.4567e-05),
    3: (0.0, -0.00089735, 4.6463e-05),
    4: (0.0, -0.00061437, 3.0689e-05),
    6: (0.0, -0.00020881, 0.0),
    7: (0.0, 0.0037741, 0.0),
    8: (0.0, 0.011838, -0.00014228),
    9: (0.0, 0.0073941, 0.00010081),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-48.0, 1.0, 1.7432),  # 1
        (5.6908, 1.4977, None),
        (7.4496, 1.5669, 1.84666),
        (12.8049, d4, None),
        (INF, -0.5, None),  # 5
        (4.7641, 2.3639, 1.497),
        (-7.9339, 0.8763, None),
        (-4.2374, 1.0952, 1.84666),
        (-6.5441, d9, None),
        (INF, 0.96, 1.54771),  # 10
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209296B2/example-2")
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
