"""Projection lens, 6 elements, 35 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.0, 6.7778e-06, -7.0255e-10, 1.111e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.511, 2.86, 1.48749),  # 1
    (10.808, 0.99, None),
    (22.111, 1.36, 1.58913),
    (47.473, 0.7, None),
    (INF, 4.91, None),  # 5
    (-59.385, 6.67, 1.61271),
    (-13.086, 1.04, None),
    (-12.525, 1.17, 1.84666),
    (-23.247, 2.66, None),
    (-68.212, 3.19, 1.51633),  # 10
    (-47.649, 18.32, None),
    (INF, 1.95, 1.49176),
    (-17.419, 8.476685, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600488A/embodiment-4")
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
