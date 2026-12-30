"""Projection lens, 4 elements, 160 mm, f/1.2. Optiland 0.7.1.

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
DISTANCE = 1330.279  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (17.9019, -5.7677e-08, -2.5196e-12, -1.38072e-16, 2.38682e-20),
    5: (-3.85136, -6.36521e-08, -1.14203e-12, 1.17986e-17, 0.0),
    7: (-2.78436, -5.09941e-07, 2.21985e-11, 2.3901e-16, 7.60977e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (850.0, 7.0, 1.49305),  # 1
    (INF, 134.0, None),
    (164.343, 26.0, 1.51841),
    (-498.52, 0.5, None),
    (-5430.159, 11.0, 1.49305),  # 5
    (-249.618, 147.0, None),
    (-69.74, 4.0, 1.49305),
    (INF, 6.44, None),
    (INF, 10.0, 1.54),
    (INF, -0.002439182, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889417A/embodiment-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
