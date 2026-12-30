"""Projection lens, 5 elements, 9.929 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0010078, 7.9502e-05, -1.5496e-05, 1.6867e-06, -5.4521e-08),
    4: (0.0, 0.0026085, -3.7372e-05, 9.541e-06, -6.1046e-07, 3.1154e-08),
    8: (0.0, -0.00081796, -0.00044981, 9.3352e-05, -1.018e-05, 4.4544e-07),
    9: (0.0, -0.0059068, -0.00052819, 0.0001266, -1.8805e-05, 7.6003e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-7.13926, 0.8, 1.666816),  # 1
    (-10.5939, 0.548844, None),
    (-4.75711, 3.19823, 1.67679),
    (-4.23989, 1.0, None),
    (INF, 0.1, None),  # 5
    (5.393974, 2.502047, 1.617965),
    (-18.559, 0.1, None),
    (16.98693, 0.8, 1.68916),
    (3.146381, 7.379251, None),
    (7.498392, 3.045746, 1.514562),  # 10
    (95.87982, 0.390549, None),
    (INF, 0.4, 1.508469),
    (INF, 0.306, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8228611B2/example-1")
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
