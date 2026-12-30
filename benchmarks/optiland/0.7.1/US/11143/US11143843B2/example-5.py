"""Dot projector lens, 2 lenses, 3.33 mm, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.147, -0.16234, 0.87888, -8.6559, 39.419, -107.05, 156.14, -98.248),
    2: (-0.0226, 0.94369, 4.5172, -25.322, 242.99, -171.73, 0.0, 0.0),
    3: (-44.3554, -2.8546, 26.308, -267.71, 1699.0, -5866.8, 7723.6, 0.0),
    4: (-0.2728, -0.005824, -0.090683, 0.67866, -3.0133, 7.0028, -8.3009, 3.8635),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.7176, 1.1292, 1.53),  # 1
    (0.7276, 0.4505, None),
    (-1.3104, 1.3695, 1.51),
    (-0.8798, 0.053, None),
    (INF, 10000.0, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11143843B2/example-5")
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
