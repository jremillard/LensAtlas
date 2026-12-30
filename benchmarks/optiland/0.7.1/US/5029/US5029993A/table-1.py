"""Projection lens for a television tube, wide angle, F/1. Optiland 0.7.1.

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
DISTANCE = 701.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.3741, -1.769e-06, -3.445e-09, 2.5723e-12, -5.3853e-16),
    2: (0.2738, -1.8085e-06, -2.5767e-09, 2.6339e-12, -5.7156e-16),
    5: (-138.085, 1.8057e-06, -7.4569e-10, -5.7472e-13, 7.5759e-17),
    6: (-1.8908, 4.8071e-08, 1.2516e-09, -1.459e-12, 1.5522e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (92.9391, 7.0487, 1.4936),  # 1
    (123.69, 16.5904, None),
    (86.3, 17.3, 1.62286),
    (-101.822, 29.6586, None),
    (181.3277, 8.012, 1.4936),  # 5
    (-152.796, 17.6, None),
    (-40.234, 3.0, 1.5401),
    (INF, 4.2, 1.41),
    (INF, 13.8, 1.5401),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5029993A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["focus"] = None  # this program cannot calculate it
print(json.dumps(out))
