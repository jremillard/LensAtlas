"""Projection lens for a television tube, 78.74 mm, F/1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.147e-07, -3.654e-10, 3.099e-15, 3.136e-17, 3.928e-21, -1.607e-22),
    2: (0.0, 4.57e-07, -6.796e-12, 1.413e-13, 2.399e-17, -2.066e-19, -4.91e-23),
    3: (-1.0, 3.57e-07, -7.17e-11, 3.577e-13, -3.528e-17, -1.217e-19, 5.967e-23),
    4: (-1.0, 3.82e-07, -3.734e-10, 4.649e-13, 2.219e-17, -2.364e-19, 1.021e-22),
    5: (0.01, -2.344e-06, -8.612e-10, -1.62e-12, 3.729e-15, -3.887e-18, 1.684e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (64.923, 8.0, 1.491),  # 1
    (167.5, 31.649, None),
    (77.213, 19.0, 1.491),
    (-82.19, 41.256, None),
    (-37.991, 2.0, 1.491),  # 5
    (INF, 7.103514, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4685774A/table-9")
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
