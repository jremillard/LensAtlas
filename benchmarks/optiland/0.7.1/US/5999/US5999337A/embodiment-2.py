"""Camera lens, 7 elements, 5.45 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00049358, -4.9283e-07, 2.4892e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.075, 1.2, 1.6691),  # 1
    (4.483, 1.35, None),
    (7.5, 1.1, 1.69895),
    (3.894, 2.18, None),
    (11.798, 2.1, 1.84666),  # 5
    (-168.59, 2.13, None),
    (INF, 3.21, None),
    (-19.5, 2.25, 1.816),
    (-6.892, 0.12, None),
    (23.37, 3.16, 1.60311),  # 10
    (-5.249, 1.2, 1.84666),
    (-34.871, 0.1, None),
    (11.592, 1.89, 1.804),
    (29.85, 4.01, None),
    (INF, 5.0, 1.51633),  # 15
    (INF, -0.001247653, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999337A/embodiment-2")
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
