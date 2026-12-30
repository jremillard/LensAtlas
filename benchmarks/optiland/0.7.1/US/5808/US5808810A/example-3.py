"""Zoom lens, 6 elements, 5.15 to 14.935 mm, f/2.87 to 4.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d6, d7, d13, d18
    1: (1.95, 8.704, 7.82, 1.2, 4.364349),
    2: (7.698, 2.956, 5.531, 3.49, 4.363796),
    3: (9.454, 1.2, 1.2, 7.82, 4.364681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00063564, -1.9176e-05, -1.0436e-06, 7.1398e-08, -5.1862e-09),
    8: (0.0, -0.0004547, -8.2785e-06, -6.2444e-07, 7.6006e-08, -2.628e-09),
    12: (0.0, -0.00025873, -1.7026e-05, 2.2742e-06, -1.9309e-07, 3.2543e-09),
}  # fmt: skip


def rows(d2, d6, d7, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (37.0217, 2.2, 1.48749),  # 1
        (-156.1195, d2, None),
        (-89.3465, 0.8, 1.60311),
        (4.1868, 1.85, None),
        (39.7462, 2.3, 1.80518),  # 5
        (-63.5644, d6, None),
        (INF, d7, None),
        (5.9306, 3.4, 1.58913),
        (-112.8018, 0.15, None),
        (18.5867, 0.8, 1.84666),  # 10
        (6.3746, 1.0, None),
        (19.2246, 2.3, 1.713),
        (-14.3982, d13, None),
        (INF, 3.2222, 1.51633),
        (INF, 1.7778, 1.617),  # 15
        (INF, 1.1111, None),
        (INF, 0.8333, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808810A/example-3")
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
