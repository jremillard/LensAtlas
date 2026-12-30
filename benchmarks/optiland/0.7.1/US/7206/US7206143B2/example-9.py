"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-34.3369, 0.0056088, -0.026842, -0.017679, 0.0),
    3: (0.0, -0.015983, -0.0041736, -0.0046832, 0.0),
    4: (-1.0931, 0.041808, -0.024778, 0.013685, 0.0),
    5: (0.0, 0.020876, -0.017603, 0.0033464, 0.0),
    6: (0.0, 0.013357, -0.0016133, -0.00083914, 0.0),
    7: (-1.8196, -0.0041349, 0.02014, -0.0031065, 0.0),
    8: (-3.1182, -0.014085, -0.002359, 0.00084456, -5.4657e-05),
    9: (-2.2781, -0.024102, 0.0015211, 1.6645e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (4.6785, 1.2146, 1.52542),
    (-1.8093, 0.3661, None),
    (-1.2152, 0.6, 1.58423),
    (-16.4106, 0.2, None),  # 5
    (12.9431, 0.85, 1.52542),
    (-3.641, 0.6191, None),
    (1.6611, 0.8002, 1.52542),
    (1.479, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-9")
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
