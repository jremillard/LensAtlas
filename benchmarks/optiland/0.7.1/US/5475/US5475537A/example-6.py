"""Coupling lens and objective for optical discs, example 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 3
EPD = 0.17  # no value depends on it
DISTANCE = 19.852  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.79279, 0.001566, -2.0097e-05, -7.5199e-06, -2.5449e-06),
    4: (-12.121, 0.0029121, -0.0010973, 0.00017111, -1.221e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-31.1, 1.5, 1.51072),  # 1
    (-13.002, 2.1, None),
    (2.3, 2.75, 1.5031),
    (-4.375, 0.5, None),
    (INF, 1.25, 1.51072),  # 5
    (INF, 1.0438, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5475537A/example-6")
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
