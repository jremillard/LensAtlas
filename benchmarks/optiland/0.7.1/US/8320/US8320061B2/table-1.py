"""Miniature camera lens, 4 elements, 2.1 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.6809, 0.0634, -0.0236, -0.4712, 0.6335, 0.0),
    2: (0.0, 0.0339, 0.4368, -0.7526, 0.5575, 0.0),
    3: (-0.5019, 0.0711, 1.1464, -1.5466, 1.1668, 0.0),
    4: (3.6355, -0.1297, 0.3096, -0.2111, 0.0816, -0.00045),
    5: (0.0, 0.0806, -0.0413, 0.0898, -0.0452, 0.0),
    6: (-0.8953, 0.2024, 0.0368, -0.0363, 0.0153, 0.0),
    7: (-5.4234, -0.0529, -0.0591, 0.0553, -0.028, 0.0),
    8: (-3.277, -0.1549, 0.1043, -0.0478, 0.0068, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.2, 1.02, 1.54),  # 1
    (-1.02, 0.16, None),
    (-0.67, 0.3, 1.63),
    (-2.39, 0.05, None),
    (-1.89, 0.65, 1.53),  # 5
    (-0.77, 0.05, None),
    (1.13, 0.48, 1.53),
    (0.67, 0.42, None),
    (INF, 0.21, 1.52),
    (INF, 0.36, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8320061B2/table-1")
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
