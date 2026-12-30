"""Reproduction lens, 6 elements, 66.283 mm, f/4.98. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (4.07646, 1.24279e-06, 6.5301e-08, -6.71611e-10, 6.54857e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (31.161, 8.988, 1.81184),  # 1
    (70.228, 3.234, None),
    (22.506, 7.007, 1.71615),
    (123.541, 1.5, 1.76857),
    (12.813, 6.576, None),  # 5
    (INF, 5.499, None),
    (-26.294, 1.5, 1.69416),
    (-33.279, 3.96, None),
    (-49.907, 1.5, 1.85505),
    (-74.04, 12.047, 1.71615),  # 10
    (-20.358, 54.3185, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7450275B2/example-3")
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
