"""Miniature camera lens, 3 elements, 1.21 mm, f/0.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.2858, 0.46769, 0.17975, -2.1171, 4.6315, -5.1227, 2.8771, -0.64897),
    2: (-5.1736, 0.2396, 7.6178, -47.582, 152.27, -268.89, 248.64, -93.59),
    4: (3.9165, 0.33971, 1.972, -23.0, 89.129, -179.3, 183.56, -76.47),
    5: (-0.41531, -0.041272, -0.54701, 2.8648, -6.15, 6.7829, -3.7949, 0.84811),
    6: (-16.841, 0.65187, -2.4944, 3.9204, -4.9051, 7.1966, -8.6139, 4.0263),
    7: (-0.36194, -0.23201, -0.95043, 1.9239, -1.7797, 0.35947, 0.40042, -0.19571),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-0.788, 0.248, 1.64),  # 1
    (-0.902, 0.253, None),
    (INF, -0.043, None),
    (3.644, 1.576, 1.67),
    (-1.223, 0.176, None),  # 5
    (1.009, 0.382, 1.64),
    (0.93, 0.3, None),
    (INF, 0.21, 1.52),
    (INF, 0.253, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12449637B2/example-3")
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
