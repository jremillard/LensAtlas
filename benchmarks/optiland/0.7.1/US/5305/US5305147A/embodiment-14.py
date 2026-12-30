"""Eyepiece, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 0.11538, 0.23258, 0.040527, -0.068627, 6.4654),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1092, 1.51633),  # 1
    (INF, 0.0328, None),
    (INF, 0.1886, None),
    (-0.5546, 0.1092, 1.58215),
    (INF, 0.4017, 1.56384),  # 5
    (-0.6915, 1.0115, None),
    (2.1613, 0.3275, 1.6968),
    (-3.0779, 0.0546, None),
    (0.8343, 0.4367, 1.72916),
    (-1.1417, 0.1092, 1.76182),  # 10
    (0.638, 0.5188, None),
    (INF, 0.1092, 1.51633),
    (INF, 0.043808, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305147A/embodiment-14")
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
