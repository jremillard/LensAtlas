"""Projection lens, 10 elements, 56.373 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-32.7461, 2.79797e-07, 2.5654e-10, -2.10937e-13, 1.18654e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (146.193, 3.0, 1.66152),  # 1
    (65.152, 10.0, None),
    (81.108, 13.0, 1.60718),
    (-552.48, 0.2, None),
    (122.178, 3.0, 1.66152),  # 5
    (41.551, 43.84, None),
    (-115.478, 2.0, 1.71615),
    (24.454, 7.0, 1.62408),
    (-1112.38, 65.32, None),
    (-157.855, 2.0, 1.79192),  # 10
    (204.273, 8.5, 1.51825),
    (-74.53, 0.3, None),
    (-421.41, 6.7, 1.51825),
    (-103.49, 0.2, None),
    (230.114, 8.5, 1.51825),  # 15
    (-103.822, 165.0, None),
    (INF, 8.0, 1.49383),
    (-96.864, 8.333372, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/embodiment-12")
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
