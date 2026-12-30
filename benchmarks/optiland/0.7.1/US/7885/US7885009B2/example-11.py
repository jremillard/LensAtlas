"""Projection lens, 5 elements, 10.6 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00015954, 8.7617e-07, 9.2452e-09, -1.6296e-10),
    10: (0.0, 0.00026779, 6.7616e-07, 9.1987e-09, 4.5472e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.812, 0.8, 1.8467),  # 1
    (3.592, 3.213, None),
    (INF, 0.5, None),
    (10.563, 1.412, 1.8467),
    (18.558, 2.056, None),  # 5
    (-3.774, 0.6, 1.8467),
    (16.949, 3.274, 1.8348),
    (-8.256, 1.033, None),
    (27.132, 4.32, 1.755),
    (-8.454, 1.097, None),  # 10
    (INF, 11.5, 1.713),
    (INF, 1.5, None),
    (INF, 2.1, 1.5163),
    (INF, -0.003929847, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-11")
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
