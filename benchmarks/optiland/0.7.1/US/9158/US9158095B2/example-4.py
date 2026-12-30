"""Miniature camera lens, 4 elements, 3.64 mm. Optiland 0.7.1.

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
    1: (0.00221, -0.0113, 0.00804, -0.0188, 0.0114),
    4: (3.358, 0.0811, -0.0248, 0.239, -0.11),
    5: (-10.0, -0.0271, -0.0724, 0.0435, -0.0662),
    6: (2.165, 0.0597, 0.0132, -0.023, 0.0048),
    7: (-0.856, 0.0732, 0.00925, -0.00587, 0.000849),
    8: (10.0, -0.0246, -0.00248, -0.00139, 0.000319),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.266, 0.734, 1.51),  # 1
    (INF, 0.5, 1.52),
    (INF, 0.05, 1.51),
    (3.142, 0.609, None),
    (60.544, 0.835, 1.59),  # 5
    (-2.867, 0.373, None),
    (-1.13, 0.6, 1.59),
    (-11.518, 0.3, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9158095B2/example-4")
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
