"""Camera lens, 6 elements, 2.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17
    1: (0.197, -0.138, 0.0, 0.125, 0.0, -0.09, 0.0, 2.0, 0.0, 0.046, 0.0, -0.01, 0.0, 3.0, 0.0, 0.001),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-10.219, 0.3023, 1.5459),  # 1
    (10.2529, 0.9964, None),
    (4.7876, 0.923, 1.5459),
    (-1.6517, 0.025, None),
    (3.6562, 0.2354, 1.6795),  # 5
    (2.009, 0.6604, None),
    (-10.9207, 0.9368, 1.5459),
    (-1.1876, 0.025, None),
    (-14.3579, 0.37, 1.6461),
    (-8.9541, 0.1651, None),  # 10
    (-28.239, 0.37, 1.5459),
    (1.1334, 0.3582, None),
    (INF, 0.11, 1.5183),
    (INF, 0.6303, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12061316B2/table-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
