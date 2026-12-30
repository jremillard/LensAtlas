"""Eyepiece, 11 mm, 50 degrees, one asphere. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.0408768, 1.70778e-05, 2.60303e-06, -5.99868e-08, 3.94897e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.0, 2.26, 1.51633),  # 1
    (-8.218, 0.2, None),
    (-111.384, 3.89, 1.49171),
    (-12.523, 0.2, None),
    (10.0, 7.8, 1.49171),  # 5
    (-16.108, 1.0, 1.84666),
    (191.447, 5.664613, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5701475A/example-4")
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
