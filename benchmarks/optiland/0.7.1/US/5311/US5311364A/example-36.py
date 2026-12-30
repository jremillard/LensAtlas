"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.023233, -9.87032e-07, 9.11501e-10, -1.25253e-11, -2.63762e-14),
    6: (0.002083, -8.2553e-06, 1.02286e-07, -3.94557e-09, 2.92095e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.45, 6.335, 1.816),  # 1
    (146.457, 1.988, 1.79202),
    (39.169, 0.1, None),
    (15.318, 2.87, 1.847),
    (10.551, 10.226, None),  # 5
    (-10.031, 2.205, 1.847),
    (-13.476, 0.1, None),
    (-84.284, 1.535, 1.81654),
    (97.325, 4.938, 1.8331),
    (-20.408, 28.704, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.089243, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-36")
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
