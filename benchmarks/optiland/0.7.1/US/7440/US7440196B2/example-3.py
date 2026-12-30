"""Camera lens, 5 elements, 7.92 mm, f/2.84. Optiland 0.7.1.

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
    9: (0.0, -0.0012493, 1.27758e-05, -2.50583e-08, 4.34187e-07),
    10: (-3.085, -0.00474704, 9.4535e-05, -8.87379e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-42.057, 0.42, 1.48749),  # 1
    (3.399, 0.22, None),
    (6.18, 0.67, 2.0033),
    (-14.525, 0.2, None),
    (INF, 0.6, None),  # 5
    (-29.64, 1.39, 1.816),
    (-2.072, 0.56, 1.80518),
    (7.489, 1.23, None),
    (-25.033, 2.26, 1.8061),
    (-4.326, 6.96, None),  # 10
    (INF, 1.0, 1.51633),
    (INF, 0.5, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7440196B2/example-3")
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
