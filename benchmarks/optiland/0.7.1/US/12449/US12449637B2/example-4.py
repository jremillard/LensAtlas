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
    1: (-4.435, 0.56891, -0.59888, 0.49201, -0.30509, 0.1473, -0.057423, 0.011154),
    2: (-4.9632, 0.88331, -0.46383, -0.39631, 1.6702, -1.6964, 1.0889, -0.52784),
    4: (4.8028, 0.46958, -0.98439, -0.3, 2.6298, -1.1576, -4.4583, 3.9644),
    5: (-0.39759, -0.079808, 0.050375, 0.043085, -0.079408, 0.021878, 0.010021, -0.0074394),
    6: (-14.179, 0.58215, -1.6081, 0.81621, 0.85874, -1.0176, -1.2863, 0.99248),
    7: (0.24956, 0.19228, -1.5816, 2.3761, -2.2869, 0.81667, 0.26861, -0.20496),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-0.749, 0.252, 1.64),  # 1
    (-0.89, 0.359, None),
    (INF, -0.137, None),
    (2.514, 1.62, 1.67),
    (-1.382, 0.034, None),  # 5
    (1.116, 0.315, 1.64),
    (1.237, 0.366, None),
    (INF, 0.21, 1.52),
    (INF, 0.3, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12449637B2/example-4")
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
