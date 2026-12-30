"""Projection lens, 11 elements, 16.69 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 1.966e-06, -1.133e-07, 1.078e-09, -5.355e-12, 9.792e-15),
    4: (-4.329, 3.949e-06, -1.434e-07, 1.056e-09, -4.834e-12, 8.662e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (31.63, 1.6, 1.744),  # 1
    (17.33, 10.03, None),
    (-50.59, 2.5, 1.58313),
    (25.79, 11.13, None),
    (705.99, 5.74, 1.62588),  # 5
    (-40.55, 47.93, None),
    (47.45, 3.84, 1.53172),
    (-1151.27, 19.27, None),
    (29.49, 2.71, 1.51823),
    (72.63, 2.25, None),  # 10
    (INF, 12.69, None),
    (-332.96, 1.0, 1.834),
    (17.25, 5.4, 1.48749),
    (-27.08, 2.43, None),
    (-17.91, 1.1, 1.834),  # 15
    (42.3, 4.88, 1.48749),
    (-32.19, 0.6, None),
    (103.58, 7.59, 1.48749),
    (-22.02, 0.6, None),
    (91.73, 2.72, 1.80518),  # 20
    (-178.03, 2.0, None),
    (INF, 27.24, 1.51633),
    (INF, 18.0, 1.80518),
    (INF, 12.87913, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7433130B2/embodiment-3")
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
