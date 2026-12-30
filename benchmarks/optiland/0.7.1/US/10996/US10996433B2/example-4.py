"""Dot projector lens, 2 lenses, 2.65 mm, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.1226, 0.74576, 0.82269, -0.56806, -0.14221),
    2: (-2.4927, 0.34599, 0.82827, -0.33316, 1.1853),
    3: (2.2344, 0.090238, -0.11208, 0.086073, -0.023359),
    4: (-0.3827, 0.010819, -0.0051419, 0.00038858, 0.00097104),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-0.7496, 0.4559, 1.53),  # 1
    (-0.9698, 0.9468, None),
    (-4.2262, 1.3, 1.53),
    (-1.3123, 0.05, None),
    (INF, 0.0, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996433B2/example-4")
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
