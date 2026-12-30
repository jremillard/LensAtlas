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
    2: (3.4022, -0.0084994, -0.0017163, -0.00045142, 0.0, 0.0),
    3: (0.5181, 0.001325, -0.00064911, 0.0002457, 0.0, 0.0),
    4: (-0.45708, 0.032817, -0.0020504, 0.0013072, 0.0, 0.0),
    6: (-2.9517, -0.01682, 0.004482, -0.00057865, 4.955e-05, -1.8579e-06),
    7: (-1.52469, -0.020378, 0.0012498, -6.0592e-05, 5.8964e-06, -7.7882e-07),
    8: (-2.0, -0.020906, 0.0017224, -8.2559e-05, -8.0884e-07, 8.186e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (8.763, 2.275, 1.58913),
    (-2.86, 0.841, None),
    (-1.618, 0.707, 1.5834),
    (-25.487, 1.804, 1.53048),  # 5
    (-2.436, 0.255, None),
    (2.357, 1.045, 1.53048),
    (1.842, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 1.210179, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7549809B2/example-3")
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
