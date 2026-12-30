"""Camera lens, 6 elements, 7.905 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.384, -0.00069244, 0.000114846, -9.6904e-06, 5.29379e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-17.666, 0.55, 1.51633),  # 1
    (6.063, 0.99, None),
    (27.036, 0.97, 2.0033),
    (-12.964, 1.07, None),
    (INF, 0.91, None),  # 5
    (5.343, 1.99, 1.816),
    (-5.533, 0.01, 1.56384),
    (-5.533, 0.5, 1.80518),
    (4.109, 1.7, None),
    (-367.643, 1.9, 1.8061),  # 10
    (-6.078, 5.28, None),
    (INF, 1.0, 1.51633),
    (INF, 0.5, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7440196B2/example-6")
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
