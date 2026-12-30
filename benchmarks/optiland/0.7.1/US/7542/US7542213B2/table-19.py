"""Zoom projection lens, 12 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (-0.0039, -0.023694, 0.059007, -0.05278, -0.057817, 0.062859, 7.496e-05),
    6: (-0.5801, -0.088695, 0.085342, -0.10288, -0.052627, 0.13814, -0.057287),
    14: (0.0, -0.75105, 1.5202, -4.5495, 7.7522, 0.0, 0.0),
    15: (0.0, -0.62422, 1.4641, -3.6696, 4.4768, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.4957, 0.182, 1.713),  # 1
    (1.0952, 0.4774, None),
    (-3.8819, 0.0936, 1.51633),
    (3.1649, 0.0104, None),
    (2.2711, 0.1559, 1.51007),  # 5
    (1.5854, 0.9492, None),
    (2.8617, 0.2953, 1.834),
    (-6.8726, 0.5191, None),
    (2.0155, 0.3349, 1.801),
    (-1.9491, 0.078, 1.84666),  # 10
    (4.4562, 0.8837, None),
    (1.8522, 0.1743, 1.6398),
    (-12.2936, 0.0517, None),
    (5.5962, 0.078, 1.80518),
    (1.0919, 0.1984, None),  # 15
    (-0.8811, 0.0624, 1.7495),
    (2.9919, 0.3141, 1.497),
    (-1.2026, 0.0104, None),
    (32.0898, 0.3297, 1.72916),
    (-1.3474, 0.0259, None),  # 20
    (5.4022, 0.2266, 1.713),
    (-3.6661, 0.3451, None),
    (INF, 1.5462, 1.51633),
    (INF, 0.001682, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7542213B2/table-19")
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
