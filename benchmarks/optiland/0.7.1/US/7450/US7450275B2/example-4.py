"""Reproduction lens, 6 elements, 67.107 mm, f/4.99. Optiland 0.7.1.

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
    7: (3.42964, 1.44059e-06, -3.64007e-09, 8.73006e-11, -1.1163e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (37.597, 11.104, 1.81184),  # 1
    (92.691, 5.284, None),
    (23.384, 8.43, 1.74794),
    (354.805, 1.5, 1.81263),
    (13.374, 6.93, None),  # 5
    (INF, 4.784, None),
    (-26.593, 1.532, 1.85505),
    (-29.058, 4.202, None),
    (-45.905, 1.5, 1.81263),
    (-79.405, 12.137, 1.7469),  # 10
    (-20.646, 52.6218, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7450275B2/example-4")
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
