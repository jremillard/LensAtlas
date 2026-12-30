"""Camera lens, 5 elements, 7.92 mm, f/2.83. Optiland 0.7.1.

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
    9: (0.0, -0.000560513, -2.7438e-05, -9.90355e-06, 6.5188e-07),
    10: (-5.136, -0.00397226, 0.000137419, -8.28926e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-7.051, 0.58, 1.48749),  # 1
    (6.6, 0.25, None),
    (16.012, 1.11, 2.0033),
    (-9.243, 0.2, None),
    (INF, 0.09, None),  # 5
    (5.618, 1.93, 1.816),
    (-2.988, 0.69, 1.80518),
    (4.126, 2.47, None),
    (-24.749, 2.25, 1.8061),
    (-5.211, 4.04, None),  # 10
    (INF, 1.0, 1.51633),
    (INF, 0.5, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7440196B2/example-7")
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
