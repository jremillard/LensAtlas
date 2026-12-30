"""Projection lens for a television tube, 78.18 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.877e-06, 4.169e-10, 4.372e-13, -2.819e-16, 9.486e-20, -1.511e-23),
    2: (0.0, -1.237e-06, 7.071e-10, -2.489e-15, 1.034e-16, -7.923e-20, 1.838e-23),
    5: (-1.0, 1.231e-06, 6.586e-10, 4.893e-13, 1.141e-17, -1.471e-19, 1.252e-22),
    6: (-1.0, 1.683e-06, 1.407e-09, -1.069e-14, 1.236e-16, 4.008e-20, 1.138e-22),
    7: (0.01, -7.644e-06, 1.287e-08, -1.152e-11, 6.381e-15, -2.734e-18, 7.962e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-315.328, 8.0, 1.492),  # 1
    (-169.809, 35.138, None),
    (70.326, 19.5, 1.527),
    (-270.522, 12.912, None),
    (236.802, 9.0, 1.492),  # 5
    (-232.758, 47.919, None),
    (-39.507, 3.5, 1.586),
    (-42.0, 7.0, 1.417),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4776681A/table-10")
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
