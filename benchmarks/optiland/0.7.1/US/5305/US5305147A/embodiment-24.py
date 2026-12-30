"""Eyepiece, 4 elements, 1 mm, f/1.99. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.86909, -30.035, 485.96),
    9: (0.0, -3.271, 108.77, -2049.5),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1094, 1.51633),  # 1
    (INF, 0.0328, None),
    (INF, 0.1302, None),
    (0.7148, 0.2794, 1.74063),
    (-4.1529, 0.1588, None),  # 5
    (-0.7011, 0.021, 1.78472),
    (0.5091, 0.2485, 1.62691),
    (-0.8309, 0.1918, None),
    (6.2047, 0.2702, 1.5868),
    (-0.8147, 0.2244, None),  # 10
    (INF, 0.1094, 1.51633),
    (INF, 0.0547486, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305147A/embodiment-24")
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
