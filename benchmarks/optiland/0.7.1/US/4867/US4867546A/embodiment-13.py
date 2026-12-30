"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.015461, 0.001361),
    11: (0.0, 0.14239, 0.19039),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2743, 1.51633),  # 1
    (0.8373, 1.5685, None),
    (4.2174, 0.5485, 1.5927),
    (-10.5058, 0.2194, 1.834),
    (-3.4706, 0.0549, None),  # 5
    (INF, 0.0549, None),
    (2.6304, 0.6034, 1.62041),
    (-0.7752, 0.2194, 1.80518),
    (-1.4995, 0.8795, None),
    (-2.2103, 0.2743, 1.84666),  # 10
    (-4.156, 0.703339, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4867546A/embodiment-13")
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
