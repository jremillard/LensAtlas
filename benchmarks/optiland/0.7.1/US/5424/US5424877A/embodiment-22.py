"""Endoscope objective, 6 elements, 1 mm, f/6.9. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.23739, -0.099493, 0.0),
    11: (-1.2823, 0.0040717, -0.0011266, -0.00037668),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-20.9325, 0.2617, 1.7682),  # 1
    (2.0703, 0.4082, None),
    (3.1899, 0.2093, 1.78472),
    (0.6724, 0.3253, None),
    (INF, 1.5805, 1.7725),  # 5
    (INF, 3.5444, 1.7725),
    (-2.5782, 1.4285, None),
    (4.5018, 1.3464, 1.51633),
    (-2.3994, 0.9222, 1.80518),
    (INF, 1.288, 1.56384),  # 10
    (-3.8254, 4.36042, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-22")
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
