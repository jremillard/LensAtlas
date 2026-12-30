"""Miniature camera lens, 7 elements, 1.34 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.068  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.00802, -0.000729, 3.02e-05, -6.57e-08, -5.02e-08, 1.56e-09),
    4: (0.0, 0.0108, -0.00116, 0.00158, -0.000743, 0.000177, -2.11e-05),
    8: (0.0, 0.00374, 0.000205, -0.000932, 0.000134, 0.0, 0.0),
    9: (0.0, 0.0133, -0.000296, -0.000131, -0.0001, 1.74e-05, 0.0),
    13: (0.0, 0.00869, -0.000965, -7.23e-05, -8.1e-07, 9.25e-07, 0.0),
    14: (0.0, 0.0107, 2.98e-06, -0.000479, 5.9e-05, -2.13e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.7, 0.7, 1.88),  # 1
    (4.3, 2.51, None),
    (-25.7, 0.88, 1.52),
    (2.19, 1.61, None),
    (INF, 2.92, 1.92),  # 5
    (-6.19, 0.79, None),
    (INF, 1.29, None),
    (-17.58, 1.06, 1.52),
    (-3.12, 0.1, None),
    (20.1, 0.65, 1.92),  # 10
    (3.0, 2.99, 1.77),
    (-4.91, 0.1, None),
    (-11.23, 1.9, 1.52),
    (-7.15, 0.1, None),
    (INF, 0.21, 1.51),  # 15
    (INF, 1.27, None),
    (INF, 0.4, 1.51),
    (INF, 0.13, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10598907B2/table-3")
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
