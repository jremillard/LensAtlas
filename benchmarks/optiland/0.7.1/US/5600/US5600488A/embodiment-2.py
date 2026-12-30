"""Projection lens, 7 elements, 35 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.0, -3.5023e-07, 8.9364e-11, 2.1011e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.06, 3.28, 1.58913),  # 1
    (19.328, 1.16, 1.60342),
    (9.963, 0.68, None),
    (19.338, 1.62, 1.58913),
    (45.022, 0.48, None),  # 5
    (INF, 3.15, None),
    (-172.86, 6.9, 1.53172),
    (-14.169, 1.45, 1.78472),
    (-73.544, 0.48, None),
    (-1277.17, 6.05, 1.51633),  # 10
    (-31.768, 16.36, None),
    (INF, 1.93, 1.49176),
    (-16.909, 9.870037, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600488A/embodiment-2")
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
