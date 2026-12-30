"""Objective for DVD and CD, CD, 3.069 mm, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 0.008823128701, 0.0005137300397, 9.149331834e-05, -2.180800256e-05),
    2: (-1.0, 0.02404107962, -0.006667989083, 0.001030167064, -6.529123501e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.90071, 2.15, 1.51921),  # 1
    (-6.04803, 1.3004, None),
    (INF, 1.2, 1.55),
    (INF, -5.15e-05, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6542314B2/embodiment-1-cd")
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
