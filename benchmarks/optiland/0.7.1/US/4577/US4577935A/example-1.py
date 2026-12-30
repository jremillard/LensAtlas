"""Projection television lens, 100 mm F/1.1, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 931.697  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0012926, -2.5748e-07, 4.9598e-11, -4.3105e-14, -4.0561e-19, 3.1034e-21, -3.984e-25, -3.7078e-29),
    6: (0.0, 0.0012343, 5.3314e-07, 3.8556e-12, -5.1567e-14, -2.2347e-18, 6.3548e-21, 2.2841e-24, 2.5831e-28),
    7: (0.0, -0.012265, -5.4747e-06, 1.4821e-08, -1.6228e-11, 6.2424e-15, 1.232e-18, -1.3634e-21, 2.1455e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (119.621, 16.3, 1.491),  # 1
    (INF, 53.7, None),
    (INF, 5.0, 1.538),
    (INF, 7.2, None),
    (96.436, 16.9, 1.491),  # 5
    (-80.701, 39.6, None),
    (INF, 5.0, 1.491),
    (INF, 16.30041, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4577935A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
