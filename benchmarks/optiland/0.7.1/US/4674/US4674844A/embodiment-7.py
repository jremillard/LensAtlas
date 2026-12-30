"""Endoscope objective, 6 elements, 1 mm, f/3.295. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (0.0, 0.054347),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2796, 1.51633),  # 1
    (0.7952, 1.4787, None),
    (5.3878, 0.5593, 1.5927),
    (-0.7414, 0.2237, 1.834),
    (-1.928, 0.0559, None),  # 5
    (INF, 0.0559, None),
    (1.5169, 0.2237, 1.80518),
    (0.6123, 0.6152, 1.56883),
    (-1.0448, 0.8849, None),
    (-0.7375, 0.2796, 1.84666),  # 10
    (-1.0612, 0.8010995, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4674844A/embodiment-7")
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
