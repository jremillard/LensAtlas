"""Projection lens, 5 elements, 1 mm, f/1.4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.1775, -0.05304, -0.94883, 2.0753, -0.061589, -3.4207, 3.5552, -1.2508, 0.031349, 0.018511, 0.0093023, 0.0042719),
    2: (-1.0, -0.17977, -0.13226, 0.045679, -0.65947, 1.9822, 1.8447, -7.5943, 5.2847, -0.3244, -0.19335, -0.10214, -0.050006),
    10: (0.0, 0.0, -0.063801, -0.04761, 0.071195, -0.023106, -0.035377, -0.0015617, 0.013692, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.051114, 0.043203, -0.081379, 0.012553, 0.032207, -0.0018315, -0.014982, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.685, 0.15, 1.491),  # 1
    (0.593, 1.84, None),
    (INF, 0.33, None),
    (1.923, 0.28, 1.7859),
    (-13.003, 1.36, None),  # 5
    (-0.99, 0.06, 1.8052),
    (3.277, 0.04, None),
    (8.589, 0.42, 1.713),
    (-1.301, 0.08, None),
    (1.627, 0.67, 1.4875),  # 10
    (-1.473, 0.44, None),
    (INF, 1.54, 1.5163),
    (INF, -0.009799, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8441736B2/example-1-2")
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
