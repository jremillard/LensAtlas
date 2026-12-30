"""Miniature camera lens, 3 elements, 2.07 mm, f/1.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.0065, 0.029166, -1.7844, 11.548, -39.867, 75.632, -75.805, 31.079),
    3: (39.351, -0.14488, -0.28782, 1.4292, -3.6965, 4.3074, -2.3236, 0.50901),
    4: (-2.7047, -0.42205, -2.2668, 12.148, -24.604, 25.577, -12.949, 2.4123),
    5: (-0.87547, 0.12705, -1.0585, 3.9231, -6.0785, 5.0459, -2.1664, 0.3695),
    6: (-9.8976, 0.10006, -0.093173, 0.13504, -0.1287, 0.060469, -0.011509, 0.0),
    7: (-76.635, 0.03827, -0.03984, 0.077215, -0.055936, 0.014912, -0.0013913, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.005, None),  # 1
    (3.023, 0.56, 1.618),
    (-6.654, 0.527, None),
    (-0.447, 0.246, 1.618),
    (-0.836, 0.03, None),  # 5
    (0.959, 1.158, 1.618),
    (-14.641, 0.539, None),
    (INF, 0.21, 1.508),
    (INF, 0.5, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11885930B2/example-1")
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
