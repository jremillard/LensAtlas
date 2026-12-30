"""Projection lens for a television tube, 77.83 mm, F/1.13. Optiland 0.7.1.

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
    1: (0.01, -5.76e-07, 1.94e-10, -9.6e-14, 1.78e-17),
    4: (0.01, 1.16e-06, 4.57e-10, -1.12e-13, 1.32e-17),
    5: (0.01, 7.09e-08, 1.54e-10, -4.14e-13, 9.03e-17),
    6: (-1.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.0, -4.79e-06, 1.02e-10, -7.37e-10, -5.17e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (698.318, 5.978, 1.491),  # 1
    (823.548, 34.213, None),
    (51.553, 25.758, 1.491),
    (-512.74, 13.04, None),
    (311.806, 13.61, 1.491),  # 5
    (-98.754, 33.576, None),
    (-31.518, 2.0, 1.491),
    (INF, 6.949559, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707084A/table-2")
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
