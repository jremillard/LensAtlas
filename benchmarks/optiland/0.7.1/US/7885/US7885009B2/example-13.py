"""Projection lens, 6 elements, 6.4 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0023296, -0.00011367, 2.262e-06, -3.1367e-08),
    2: (0.0, 0.0026351, -9.7837e-05, 1.6675e-06, -9.1805e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.558, 0.8, 1.8061),  # 1
    (4.023, 2.041, None),
    (-186.258, 5.306, 1.8467),
    (-13.106, 1.388, None),
    (INF, 2.15, None),  # 5
    (INF, 1.149, None),
    (-10.202, 2.425, 1.8052),
    (-7.483, 2.368, None),
    (-33.603, 0.6, 1.8467),
    (8.578, 3.42, 1.4875),  # 10
    (-10.343, 1.102, None),
    (16.016, 3.296, 1.6516),
    (-20.277, 2.544, None),
    (INF, 13.6, 1.5163),
    (INF, 0.001902902, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-13")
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
