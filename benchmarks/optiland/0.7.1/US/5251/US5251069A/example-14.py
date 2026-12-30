"""Miniature camera lens, 2 elements, 3.6 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 4
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.2907, 0.00869606, -0.000281279, 5.70323e-06),
    2: (0.7535, -0.00753936, 0.00146128, -8.611e-05),
    3: (-1.2243, 0.00249318, 0.000453902, 0.0),
    4: (-1.3098, 0.0167431, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.678, 1.0, 1.5451),  # 1
    (4.207, 3.531, None),
    (2.127, 5.315, 1.5451),
    (-23.109, 1.8, None),
    (INF, 0.7, 1.51633),  # 5
    (INF, 1.753721, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-14")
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
