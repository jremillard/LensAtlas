"""Miniature camera lens, 4 elements, 3.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.299, -0.0186, -0.00414, -0.00327, -0.00695),
    4: (4.4, 0.0485, 0.0543, -0.0724, 0.125),
    5: (10.0, 0.0154, -0.0179, 0.00541, -0.00177),
    6: (-0.369, 0.0154, -0.0179, 0.00541, -0.00177),
    7: (-1.043, 0.0677, -0.0718, 0.0385, -0.00726),
    8: (10.0, 0.014, -0.0228, 0.00591, -0.000567),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.385, 0.7, 1.51),  # 1
    (INF, 0.5, 1.52),
    (INF, 0.05, 1.6),
    (4.145, 0.698, None),
    (47.391, 1.136, 1.69),  # 5
    (-2.459, 0.387, None),
    (-1.121, 0.6, 1.59),
    (-18.762, 0.3, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9158095B2/example-1")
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
