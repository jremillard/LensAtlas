"""Camera lens, 6 elements, 7.926 mm, f/2.84. Optiland 0.7.1.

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
    10: (0.0, -0.00215144, 0.00310333, -0.00126224, 0.000180639),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-13.342, 0.55, 1.51633),  # 1
    (3.901, 0.53, None),
    (6.666, 1.27, 2.0033),
    (-19.454, 0.71, None),
    (INF, 0.33, None),  # 5
    (5.582, 0.92, 1.816),
    (-4.442, 0.01, 1.56384),
    (-4.442, 0.5, 1.80518),
    (3.935, 0.54, None),
    (-36.446, 1.8, 1.8061),  # 10
    (-5.838, 5.77, None),
    (INF, 1.0, 1.51633),
    (INF, 0.52, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7440196B2/example-4")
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
