"""Reproduction lens, 6 elements, 66.335 mm, f/5.04. Optiland 0.7.1.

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
    7: (4.32048, -2.57274e-06, -7.12063e-09, 1.81444e-10, -2.24295e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.99, 6.78, 1.88815),  # 1
    (50.214, 4.813, None),
    (20.027, 5.049, 1.88815),
    (45.4, 1.5, 1.81263),
    (12.425, 5.023, None),  # 5
    (INF, 5.991, None),
    (-30.035, 1.5, 1.85505),
    (-39.088, 4.667, None),
    (-51.307, 1.5, 1.85505),
    (-81.273, 14.461, 1.66152),  # 10
    (-21.11, 48.9788, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7450275B2/example-2")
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
