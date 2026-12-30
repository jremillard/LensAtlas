"""Projection lens, 11 elements, 8.368 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.42  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.821, 6.86704e-06, -2.84461e-09, 1.50993e-12, -1.94e-16),
    2: (-0.801, 6.0171e-06, -3.21297e-09, 9.1878e-13, -1.67004e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (256.842, 8.0, 1.49018),  # 1
    (256.842, 0.6, None),
    (60.393, 3.5, 1.7859),
    (25.271, 9.25, None),
    (66.247, 3.0, 1.834),  # 5
    (22.532, 12.1, None),
    (-46.803, 2.5, 1.7859),
    (100.989, 3.01, None),
    (48.807, 2.12, 1.84666),
    (31.833, 18.0, 1.60342),  # 10
    (-42.353, 57.42, None),
    (48.347, 3.0, 1.84666),
    (490.773, 13.66, None),
    (INF, 13.12, None),
    (-18.87, 1.35, 1.84666),  # 15
    (29.279, 6.64, 1.48749),
    (-19.773, 0.3, None),
    (57.642, 6.0, 1.48749),
    (-28.187, 0.3, None),
    (102.647, 4.26, 1.68893),  # 20
    (-68.56, 11.0, None),
    (INF, 23.0, 1.51633),
    (INF, 2.75, None),
    (INF, 3.0, 1.51633),
    (INF, 0.026989, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6542316B2/table-1")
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
