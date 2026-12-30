"""Projection lens, 7 elements, 5.193 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-78.2722, 2.707137e-05, -2.742295e-08, 1.452793e-11, -8.520586e-16),
    2: (-7.20955, 6.415367e-05, -4.696068e-08, -8.261424e-11, 7.961801e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (72.065, 5.52, 1.49),  # 1
    (22.487, 20.3, None),
    (-381.932, 1.84, 1.74),
    (14.974, 56.12, None),
    (30.988, 3.54, 1.72),  # 5
    (137.156, 24.29, None),
    (INF, 5.88, None),
    (70.074, 4.21, 1.49),
    (-11.748, 1.98, 1.81),
    (-23.884, 13.54, None),  # 10
    (25.142, 1.38, 1.76),
    (13.696, 8.09, 1.49),
    (-22.802, 1.94, None),
    (INF, 10.0, 1.52),
    (INF, 3.0, None),  # 15
    (INF, 3.0, 1.49),
    (INF, 0.48, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7551363B2/table-1")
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
