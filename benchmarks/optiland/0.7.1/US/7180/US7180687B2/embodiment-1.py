"""Miniature camera lens, 3 elements, 4.61 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-21.3341, 0.0, -0.15402, 0.0, 0.012227, 0.0, 0.0015459, 0.0, 0.00057028),
    4: (-5.2501, 0.0, -0.12598, 0.0, 0.0083915, 0.0, -0.00069724, 0.0, -8.6252e-05),
    5: (-1.3226, 0.038334, -0.07387, -0.0098368, -0.011375, 0.0096096, -0.000482, 0.0027109, -0.0013076),
    6: (-0.912636, 0.023908, -0.17334, 0.072578, -0.00094077, -0.013384, 0.0059379, -0.00078053, -3.8229e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.9426, 1.5, 1.755),  # 1
    (12.3796, 0.9, None),
    (-2.4009, 1.3, 1.50869),
    (-1.3816, 0.1, None),
    (2.8112, 0.75, 1.50869),  # 5
    (1.5705, 1.78, None),
    (INF, 0.8, 1.5168),
    (INF, 0.018351, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7180687B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
