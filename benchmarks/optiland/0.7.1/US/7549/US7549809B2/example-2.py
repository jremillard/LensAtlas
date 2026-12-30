"""Miniature camera lens, 4 elements, 5.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-4.9069, -0.0095738, -0.0021713, -0.00058771, 0.0, 0.0),
    3: (0.5794, 0.00066482, -0.00038456, 0.00015379, 0.0, 0.0),
    4: (-0.46156, 0.031533, -0.0017201, 0.0012955, 0.0, 0.0),
    6: (-2.2079, -0.018636, 0.0043948, -0.00056407, 5.2584e-05, -2.212e-06),
    7: (-1.57638, -0.018925, 0.0014664, -6.6127e-05, 1.0534e-06, -2.4646e-07),
    8: (-2.0, -0.02121, 0.002068, -0.00011929, 1.5919e-06, 4.1411e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (8.629, 1.992, 1.48749),
    (-2.769, 1.132, None),
    (-1.614, 0.7, 1.5834),
    (-12.444, 1.617, 1.53048),  # 5
    (-2.221, 0.1, None),
    (2.699, 1.408, 1.53048),
    (2.062, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 1.188524, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7549809B2/example-2")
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
