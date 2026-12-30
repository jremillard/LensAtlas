"""Lens of an optical disc drive, one aspheric element, f = 5 mm, NA 0.45, magnification -1/4.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.25  # no value depends on it
DISTANCE = 25.9081  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.017335, -4.25226e-05, -0.000859107, -4.78003e-05, -3.50121e-05, 7.35455e-06, -6.72991e-07, -2.89961e-07, -9.42818e-08),
    2: (-39.0943, 0.0, 0.00193107, 0.0, -7.67225e-05, 0.0, 1.5583e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.5206, 6.394, 1.78569),  # 1
    (-11.32656, 2.24282, None),
    (INF, 1.2, 1.55),
    (INF, -7.557e-07, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4768867A/embodiment-8")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
