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

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, -0.30802, 1.6161),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0263, None),  # 1
    (INF, 0.0876, 1.51633),
    (INF, 0.1926, None),
    (INF, 0.0876, 1.51633),
    (INF, 0.0963, None),  # 5
    (0.7068, 0.1734, 1.7859),
    (5.8596, 0.0438, None),
    (-1.6385, 0.07, 1.7847),
    (0.7826, 0.0832, None),
    (2.8652, 0.1165, 1.883),  # 10
    (-1.2074, 0.0394, None),
    (-7.6465, 0.0788, 1.70154),
    (-1.2684, 0.2097, None),
    (INF, 0.0963, 1.52),
    (INF, 0.0175, None),  # 15
    (INF, 0.4106, 1.54869),
    (INF, 0.0175, None),
    (INF, 0.3152, 1.8061),
    (INF, 0.035, 1.51633),
    (INF, 0.022687, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270825A/embodiment-5")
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
