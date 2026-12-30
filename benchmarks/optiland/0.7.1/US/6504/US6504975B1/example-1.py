"""Coupling lens from laser diode to glass fiber with a diffractive back face, f = 1.093 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 3  # not given in the patent
EPD = 0.055  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.972684, -0.379205, 0.387138, 3.16389, -9.42199),
    4: (0.744535, -0.024325, 0.262887, 1.79167, -4.4555),
    5: (0.744414, -0.0243133, 0.26285, 1.79187, -4.45597),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.48),  # 1
    (INF, 1.0, None),
    (1.183841, 1.0, 1.523306),
    (-1.257, 0.0, 7901.0),
    (-1.25695, 2.4151, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6504975B1/example-1")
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
out["track"] = None  # this program cannot calculate it
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
