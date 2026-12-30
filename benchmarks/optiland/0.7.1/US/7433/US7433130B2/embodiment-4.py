"""Projection lens, 11 elements, 16.69 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 3.325e-06, -1.072e-07, 9.28e-10, -4.416e-12, 7.875e-15),
    4: (-4.329, 1.074e-05, -1.779e-07, 1.11e-09, -4.812e-12, 8.364e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.29, 1.6, 1.744),  # 1
    (17.02, 9.91, None),
    (-72.76, 2.5, 1.58313),
    (24.34, 17.1, None),
    (-51925.77, 5.32, 1.62588),  # 5
    (-47.06, 31.58, None),
    (46.69, 3.55, 1.66998),
    (213.8, 29.25, None),
    (32.05, 2.45, 1.48749),
    (82.78, 7.0, None),  # 10
    (INF, 3.99, None),
    (4790.18, 1.0, 1.834),
    (18.45, 5.06, 1.48749),
    (-33.27, 2.71, None),
    (-17.98, 1.1, 1.834),  # 15
    (45.1, 5.19, 1.48749),
    (-26.39, 0.44, None),
    (103.08, 7.55, 1.48749),
    (-22.83, 5.96, None),
    (175.98, 2.75, 1.80518),  # 20
    (-98.28, 2.0, None),
    (INF, 27.24, 1.51633),
    (INF, 18.0, 1.80518),
    (INF, 12.87095, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7433130B2/embodiment-4")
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
