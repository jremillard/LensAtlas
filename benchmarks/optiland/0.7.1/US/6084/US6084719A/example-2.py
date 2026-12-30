"""Projection lens, 11 elements, 21.28778 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.385, 2.625e-06, -4.855e-10, 3.267e-14, 1.277e-16),
    17: (3.481, -5.925e-06, 1.908e-10, -3.366e-12, -3.604e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (118.655, 4.0, 1.49171),  # 1
    (43.042, 14.92, None),
    (36.775, 2.5, 1.51633),
    (19.166, 26.1, None),
    (-35.84, 1.8, 1.51633),  # 5
    (69.116, 0.56, None),
    (39.16, 6.25, 1.84666),
    (-117.458, 8.4, None),
    (INF, 2.15, None),
    (-240.4, 4.8, 1.834),  # 10
    (-42.751, 4.35, None),
    (-24.062, 2.0, 1.84666),
    (35.614, 12.7, 1.6968),
    (-35.618, 9.85, None),
    (51.084, 16.3, 1.60311),  # 15
    (-131.572, 12.3, None),
    (65.728, 13.8, 1.49171),
    (-53.45, 2.6, None),
    (-40.268, 2.5, 1.51633),
    (-81.745, 0.2, None),  # 20
    (INF, 4.9, 1.49),
    (INF, 18.19747, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084719A/example-2")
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
