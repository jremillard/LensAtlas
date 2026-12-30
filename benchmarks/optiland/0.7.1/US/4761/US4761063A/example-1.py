"""Projection television lens, 5 lenses, F/1, f = 86.17 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.006, -2.54e-07, 1.788e-10, -3.514e-14, -2.178e-18),
    2: (0.0, 5.209e-07, 9.383e-11, -4.152e-14, -1.987e-18),
    3: (0.0, -5.173e-07, -3.61e-10, 7.188e-14, 2.12e-19),
    4: (0.0, -1.004e-06, -3.91e-10, 1.999e-13, -2.112e-17),
    7: (0.0, -1.031e-07, -1.391e-09, 7.939e-13, -8.641e-16),
    8: (0.0, 3.907e-07, -1.024e-09, 1.928e-13, -4.734e-16),
    9: (-1.0, 1.727e-07, -2.407e-09, 1.528e-12, -6.997e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (102.299, 10.0, 1.492),  # 1
    (824.017, 9.329, None),
    (182.112, 4.0, 1.596),
    (93.989, 19.98, None),
    (70.319, 22.626, 1.519),  # 5
    (-182.116, 22.029, None),
    (209.252, 9.036, 1.492),
    (-411.168, 37.0, None),
    (-31.637, 4.0, 1.491),
    (-48.0, 5.0, 1.438),  # 10
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4761063A/example-1")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
