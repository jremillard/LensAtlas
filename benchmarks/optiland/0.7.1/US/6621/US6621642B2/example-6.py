"""Zoom lens, 5 elements, 3.1 to 8.9 mm, f/1.94 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.15  # no value depends on it

POSITIONS = {  # d2, d6, d10
    1: (8.32, 0.8, 0.2491226),
    2: (2.86, 3.45, 0.2772815),
    3: (1.205, 5.849, 0.2413087),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0035135, -0.00016331, 3.6714e-06, -3.0627e-08),
    2: (0.0, 0.0014769, 0.00028048, -3.9132e-05, 1.2947e-06),
    3: (0.0, -0.0015278, 5.5644e-05, -5.8102e-06, -2.9753e-07),
    5: (0.0, -0.00039872, 0.0046257, -0.0030957, 0.00022852),
    7: (0.0, -0.005177, -0.0022711, 0.00035648, -2.4612e-05),
    8: (0.0, 0.0024581, -0.0054894, 0.00084949, -4.8582e-05),
}  # fmt: skip


def rows(d2, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-20.946, 1.027, 1.522),  # 1
        (4.831, d2, None),
        (4.255, 6.0, 1.77188),
        (-4.003, 1.0, 1.84506),
        (-23.215, 0.2, None),  # 5
        (INF, d6, None),
        (4.579, 1.029, 1.522),
        (6.909, 0.249, None),
        (INF, 2.2, 1.5168),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621642B2/example-6")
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
