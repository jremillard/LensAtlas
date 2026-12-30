"""Endoscope objective, 7 elements, 1 mm, f/5.21. Optiland 0.7.1.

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
    3: (0.0, 0.23807, -0.13456),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0924, 1.769),  # 1
    (INF, 0.0616, None),
    (6.0741, 0.4004, 1.78472),
    (INF, 0.1232, 1.58144),
    (0.3696, 0.2464, None),  # 5
    (INF, 0.7894, 1.8061),
    (INF, 2.0932, 1.8061),
    (-1.277, 0.0924, None),
    (3.0909, 0.9239, 1.60311),
    (-0.9192, 0.308, 1.84666),  # 10
    (-3.2067, 0.8442, None),
    (-0.7998, 0.308, 1.58144),
    (INF, 0.7083, 1.60311),
    (-1.2141, 0.91487, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-7")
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
