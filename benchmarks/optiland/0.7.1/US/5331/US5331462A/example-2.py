"""Projection lens, 7 elements, 94.8 mm, f/3.6. Optiland 0.7.1.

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
    1: (0.0, 4.615e-07, -3.555e-11, -7.66e-14, 4.15e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (362.72, 4.0, 1.49171),  # 1
    (2049.02, 0.5, None),
    (92.64, 7.58, 1.69895),
    (-886.1, 3.5, 1.7725),
    (34.62, 51.38, None),  # 5
    (99.46, 6.55, 1.5927),
    (579.22, 34.85, None),
    (-143.31, 4.0, 1.84666),
    (274.38, 1.74, None),
    (-569.61, 6.7, 1.60311),  # 10
    (-67.48, 0.2, None),
    (510.54, 7.07, 1.6968),
    (-101.42, 183.0583, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5331462A/example-2")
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
