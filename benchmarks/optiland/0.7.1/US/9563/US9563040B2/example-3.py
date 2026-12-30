"""Endoscope objective, 7 elements, 0.574 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.029  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.080806, -0.062208, 0.00978987, 0.00806216),
    5: (0.0, -0.000615673, -0.00860821, 0.00184745, -0.000168134),
    15: (0.0, 0.0575488, 0.0184501, -0.0143676, 0.00806216),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.515625, 1.9343),  # 1
    (-4.91864, 0.25, 1.7682),
    (0.80388, 0.741094, None),
    (-3.88773, 1.333333, 1.5163),
    (2.5754, 0.25042, None),  # 5
    (INF, 0.625, 1.5163),
    (INF, 0.05, None),
    (INF, 0.310778, None),
    (786.25122, 1.015625, 1.816),
    (-3.62923, 0.166667, None),  # 10
    (3.0, 1.40625, 1.816),
    (-2.98777, 0.390625, 1.9343),
    (-65.80744, 0.477509, None),
    (4.8792, 1.32624, 1.5163),
    (-3.58578, 0.616667, None),  # 15
    (INF, 0.833333, 1.5163),
    (INF, 0.833333, 1.5163),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9563040B2/example-3")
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
