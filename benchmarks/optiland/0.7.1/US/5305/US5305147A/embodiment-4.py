"""Eyepiece, 4 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, -0.37644, -1.8355),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1278, 1.51633),  # 1
    (INF, 0.0383, None),
    (INF, 0.1278, None),
    (0.5566, 0.3263, 1.6968),
    (-1.6432, 0.0498, None),  # 5
    (-1.9278, 0.2739, 1.71736),
    (0.2558, 0.1191, None),
    (0.5213, 0.3053, 1.72916),
    (-0.2884, 0.0622, 1.53113),
    (-1.716, 0.1917, None),  # 10
    (INF, 0.1278, 1.51633),
    (INF, 0.056714, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305147A/embodiment-4")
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
