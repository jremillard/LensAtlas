"""Projection television lens, 100 mm F/1.3, figure 1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -8.602e-08, -1.6183e-11, -9.0629e-16, -1.4306e-19),
    9: (-1.0, 8.502e-07, 1.047e-11, 7.0244e-14, -1.3909e-17),
    10: (-1.0, -2.3211e-06, 4.9388e-10, -3.4879e-13, -1.1994e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (145.887, 3.5, 1.492),  # 1
    (177.1, 107.65, None),
    (71.54, 25.0, 1.623),
    (-143.81, 2.5, 1.678),
    (139.41, 0.8, None),  # 5
    (92.67, 16.5, 1.518),
    (-257.11, 2.0, None),
    (INF, 2.5, 1.492),
    (-963.187, 54.65, None),
    (-50.3048, 4.0, 1.492),  # 10
    (INF, 3.40225, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4778264A/figure-1")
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
