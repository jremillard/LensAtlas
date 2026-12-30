"""Coupling lens and objective for optical discs, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 3
EPD = 0.27  # no value depends on it
DISTANCE = 10.0045  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.77556, 0.0010037, -0.00011849, 5.6963e-07, -3.5681e-06),
    4: (-11.942, 0.00047219, -0.00025421, -4.8989e-07, 2.261e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-59.952, 1.5, 1.51072),  # 1
    (-11.119, 12.9, None),
    (2.285, 2.75, 1.5031),
    (-4.063, 0.5, None),
    (INF, 1.25, 1.51072),  # 5
    (INF, 1.0948, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5475537A/example-1")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
