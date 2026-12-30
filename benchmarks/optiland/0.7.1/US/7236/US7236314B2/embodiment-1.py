"""Miniature camera lens, 3 elements, 3.88 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 0.057412443, 0.090357481, -0.16258233, 0.18935324, -0.070949038),
    2: (-25.70336, 0.11765694, 0.71733489, -8.6683466, 35.231229, -51.309397),
    3: (0.4515092, 0.018596367, -0.0070811228, 1.8135152, -3.0730054, 0.0),
    4: (-0.531608, -0.0044394887, -0.052206289, 0.13607374, -0.10480404, 0.014336758),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.254371, 1.0, 1.5435),  # 1
    (2.891737, 0.7, None),
    (-0.8398514, 0.6, 1.5854),
    (-1.422601, 0.1, None),
    (4.534197, 1.65, 1.816),  # 5
    (-67.19731, 1.107396, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7236314B2/embodiment-1")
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
