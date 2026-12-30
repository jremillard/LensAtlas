"""Projection lens for a television tube, 84.99 mm, F/1.1. Optiland 0.7.1.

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
    1: (0.01, -1.9e-07, 1.97e-11, -2.32e-14, 3.81e-18),
    4: (0.01, 9.86e-07, 4.14e-10, -2.06e-13, 9.29e-17),
    7: (0.01, -2.19e-06, 5.54e-09, -5.63e-12, 2.21e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (95.282, 11.21, 1.491),  # 1
    (149.554, 46.218, None),
    (53.438, 24.381, 1.491),
    (559.853, 19.172, None),
    (339.239, 9.087, 1.658),  # 5
    (-124.636, 29.819, None),
    (-38.499, 2.0, 1.491),
    (INF, 5.953499, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707084A/table-4")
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
