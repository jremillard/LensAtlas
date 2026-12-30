"""Miniature camera lens, 3 elements, 1.552 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.077  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.14, 0.474, -0.752, 3.57, -6.42),
    5: (38.1, 0.233, 0.149, -4.41, 14.8),
    6: (587.0, -0.21, -1.25, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.237, None),  # 1
    (0.931, 0.191, 1.515),
    (INF, 0.621, 1.713),
    (INF, 0.15, 1.6363),
    (-3.554, 0.1, None),  # 5
    (-13.306, 0.05, 1.6363),
    (INF, 0.3, 1.5163),
    (INF, 0.1, None),
    (INF, 0.2, 1.5163),
    (INF, 0.49, None),  # 10
    (INF, -0.002905, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8031415B2/example-3")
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
