"""Projection lens for a television tube, 77.973 mm, F/1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.419e-07, -6.711e-11, 4.795e-14, -4.185e-17),
    4: (-1.0, -1.526e-07, 2.051e-12, 8.352e-14, -3.699e-17),
    8: (0.01, 9.403e-07, 6.194e-10, -2.664e-13, 1.667e-16),
    9: (0.01, -3.065e-06, 6.091e-09, -6.773e-12, 3.125e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (83.111, 8.0, 1.492),  # 1
    (128.317, 31.413, None),
    (-56.939, 7.0, 1.492),
    (-71.776, 0.5, None),
    (53.181, 21.0, 1.517),  # 5
    (1904.008, 8.25, None),
    (123.907, 9.0, 1.492),
    (-163.606, 36.926, None),
    (-34.78, 2.0, 1.492),
    (INF, 7.147887, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682862A/table-3")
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
