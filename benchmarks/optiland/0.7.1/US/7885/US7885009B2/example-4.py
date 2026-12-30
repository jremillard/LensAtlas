"""Projection lens, 4 elements, 9.9 mm, f/2.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00011144, -2.2527e-05, 5.1184e-07, 1.1023e-09),
    10: (0.0, -6.3742e-05, -2.3335e-05, 4.9603e-07, -9.3911e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (69.822, 1.46, 1.8467),  # 1
    (-34.545, 1.2, None),
    (INF, 2.73, None),
    (INF, 1.91, None),
    (-4.496, 0.6, 1.8467),  # 5
    (25.212, 0.14, None),
    (200.003, 3.9, 1.7725),
    (-5.723, 0.1, None),
    (16.985, 2.56, 1.768),
    (-24.797, 2.16, None),  # 10
    (INF, 12.0, 1.7725),
    (INF, 2.1, 1.5163),
    (INF, 0.007368809, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
