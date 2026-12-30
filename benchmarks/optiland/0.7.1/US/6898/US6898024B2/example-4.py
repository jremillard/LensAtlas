"""Optical disc lens or collimator, 7 elements, 8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 1  # not given in the patent
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (0.0, -1e-05),
    2: (0.0, -1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.5, 1.5066),  # 1
    (INF, 1.75, None),
    (33.4, 4.0, 1.4464),
    (-10.7, 1.0, 1.5343),
    (-120.0, 0.1, None),  # 5
    (9.49, 6.0, 1.4464),
    (-10.7, 1.0, 1.5343),
    (120.0, 0.1, None),
    (6.37, 2.5, 1.5072),
    (11.68, 0.1, None),  # 10
    (3.43, 2.5, 1.5072),
    (2.94, 0.47, None),
    (6.59, 1.5, 1.6053),
    (11.57, 0.7, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6898024B2/example-4")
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
