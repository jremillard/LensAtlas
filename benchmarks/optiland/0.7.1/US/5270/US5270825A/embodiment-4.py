"""Telephoto lens, 4 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6
    6: (0.0, 0.076013, 0.35469, 0.63098),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0263, None),  # 1
    (INF, 0.0876, 1.51633),
    (INF, 0.1927, None),
    (INF, 0.0876, 1.51633),
    (INF, 0.0964, None),  # 5
    (0.6745, 0.1734, 1.7859),
    (5.9213, 0.0436, None),
    (-1.123, 0.0701, 1.78472),
    (0.6375, 0.0816, None),
    (3.41, 0.1165, 1.883),  # 10
    (-1.1935, 0.0392, None),
    (3.1698, 0.0788, 1.6968),
    (-1.4952, 0.2134, None),
    (INF, 0.0964, 1.52),
    (INF, 0.0175, None),  # 15
    (INF, 0.1209, 1.54869),
    (INF, 0.1577, 1.54869),
    (INF, 0.1323, 1.54869),
    (INF, 0.0175, None),
    (INF, 0.3153, 1.8061),  # 20
    (INF, 0.035, 1.51633),
    (INF, 0.022621, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270825A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
