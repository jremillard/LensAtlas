"""Projection television lens of three plastic lenses, 100 mm F/1.1, example 1. Optiland 0.7.1.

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
    1: (-1.0, -3.167e-08, -1.822e-11, 2.0329e-15, 9.9295e-20),
    3: (-1.0, 1.6086e-07, 4.2009e-11, -2.3208e-14, 7.2981e-18),
    4: (-1.0, 4.0781e-07, -2.7097e-11, -1.3936e-14, 5.9022e-18),
    5: (-1.0, -4.1541e-06, 7.9261e-10, 6.9213e-13, 8.1224e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (155.38, 2.7, 1.492),  # 1
    (185.45, 138.9, None),
    (62.41, 30.9, 1.492),
    (-146.18, 69.4, None),
    (-58.83, 3.0, 1.492),  # 5
    (INF, 2.155965, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634238A/example-1")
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
