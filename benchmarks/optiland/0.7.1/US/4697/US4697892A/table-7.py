"""Projection lens for a television tube, 133.2 mm, F/1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.01, -7.48e-08, -4.12e-12, -5.56e-16, 2.91e-20),
    4: (0.01, -9.3e-08, 1.94e-11, -1.57e-15, 1.08e-19),
    8: (0.01, 7.22e-07, -2.45e-10, 1.76e-13, -5.59e-17),
    9: (0.01, 9.77e-07, -4.23e-10, 1.82e-13, 3e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (175.713, 13.0, 1.491),  # 1
    (464.585, 79.614, None),
    (85.923, 28.95, 1.491),
    (-4411.9, 39.721, None),
    (78.041, 9.788, 1.5161),  # 5
    (159.04, 6.408, None),
    (INF, 5.0, 1.491),
    (1352.187, 27.319, None),
    (-50.861, 3.0, 1.491),
    (INF, 8.526075, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-7")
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
