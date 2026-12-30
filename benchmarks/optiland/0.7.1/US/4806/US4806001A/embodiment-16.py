"""Endoscope objective, 6 elements, 1 mm, f/2.998. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4
    1: (0.0, 0.024015),
    13: (0.0, -0.012297),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.9663, 0.3906, 1.883),  # 1
    (0.8272, 1.007, None),
    (INF, 0.3906, 1.53172),
    (INF, 0.1875, None),
    (3.0194, 0.5469, 1.72825),  # 5
    (-2.9267, 0.1334, None),
    (INF, 0.2955, None),
    (5.6257, 0.7125, 1.58913),
    (-0.9698, 0.3125, 1.80518),
    (-1.9298, 0.2068, None),  # 10
    (2.5655, 0.5469, 1.6583),
    (-12.9642, 0.3383, None),
    (-1.2924, 0.2734, 1.80518),
    (-4.2008, 0.3775, None),
    (INF, 0.7813, 1.54869),  # 15
    (INF, -0.081998, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-16")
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
