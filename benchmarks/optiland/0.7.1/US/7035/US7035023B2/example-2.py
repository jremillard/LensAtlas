"""Miniature camera lens, 3 elements, 4.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (11.9204, -0.0799231, 0.0348264, -0.39764, 0.425675),
    3: (-5.30315, -0.266192, 0.2377, -0.217984, 0.0783461),
    4: (-2.27857, -0.0667579, 0.175921, -0.19524, 0.0934029),
    5: (-19.7347, 0.0247475, 0.0291784, -0.0140981, 0.00253952),
    6: (-6.04971, 0.00313146, -0.000110723, 5.84522e-05, -4.99909e-06),
    7: (-19.9347, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (4.378, 1.3, 1.7143),
    (-1.276, 0.29, None),
    (-0.797, 1.0, 1.83917),
    (-3.413, 0.7, None),  # 5
    (3.086, 1.45, 1.69384),
    (9.047, 0.5, None),
    (INF, 0.75, 1.51633),
    (INF, 0.948332, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-2")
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
