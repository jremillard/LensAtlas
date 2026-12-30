"""Endoscope objective, 7 elements, 1 mm, f/5.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.11335, -0.038725),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1185, 1.769),  # 1
    (INF, 0.079, None),
    (-56.3732, 0.5136, 1.78472),
    (INF, 0.158, 1.58144),
    (0.4741, 0.3161, None),  # 5
    (INF, 1.0124, 1.8061),
    (INF, 2.6857, 1.8061),
    (-1.7177, 0.1185, None),
    (2.9925, 1.1853, 1.603),
    (-1.3612, 0.3951, 1.84666),  # 10
    (-3.8561, 0.697, None),
    (-1.1928, 0.3951, 1.5927),
    (INF, 0.9087, 1.51728),
    (-1.6083, 1.173899, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-9")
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
