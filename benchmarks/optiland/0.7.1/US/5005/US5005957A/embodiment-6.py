"""Endoscope objective, 7 elements, 1 mm, f/5.2. Optiland 0.7.1.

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
    3: (0.0, 0.20085, -0.2242),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0834, 1.769),  # 1
    (INF, 0.0556, None),
    (4.6851, 0.3615, 1.78472),
    (INF, 0.1112, 1.58144),
    (0.3337, 0.2225, None),  # 5
    (INF, 0.7131, 1.8061),
    (INF, 1.8898, 1.8061),
    (-1.2954, 0.0834, None),
    (1.7066, 0.8343, 1.60311),
    (-0.9557, 0.2781, 1.84666),  # 10
    (-7.5841, 0.8089, None),
    (-0.6839, 0.2781, 1.58144),
    (INF, 0.6396, 1.60311),
    (-1.034, 0.8261497, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-6")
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
