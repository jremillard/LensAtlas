"""Projection lens for a television tube, 103.09 mm, F/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -0.0002275, 0.0, -3.371e-07, 0.0, -1.12e-10, 0.0, 2.48e-15, 0.0, -2.861e-18),
    6: (0.0, 0.0, 4.181e-06, 3.755e-07, -2.16e-09, -4.283e-10, -1.589e-12, 2.401e-13, 3.542e-17, -4.216e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (138.291, 10.02, 1.49375),  # 1
    (551.418, 42.75, None),
    (347.059, 29.76, 1.60548),
    (-104.888, 10.21, None),
    (142.523, 22.04, 1.49375),  # 5
    (290.336, 49.17, None),
    (-57.8, 5.0, 1.51825),
    (INF, 2.0, None),
    (INF, 6.1, 1.442),
    (INF, 10.9, 1.54212),  # 10
    (5000.0, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682861A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
