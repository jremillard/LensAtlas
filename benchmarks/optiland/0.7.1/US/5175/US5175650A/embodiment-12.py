"""Endoscope objective, 4 elements, 1 mm, f/3.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.02276, -0.00071077),
    7: (0.0, -0.020373, 0.0015996),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.4252, 0.6582, 1.51633),  # 1
    (0.7634, 0.5806, None),
    (INF, 1.3603, 1.51633),
    (INF, 0.2327, None),
    (-1.8851, 1.2486, 1.883),  # 5
    (-1.9074, 0.1586, None),
    (3.3202, 0.3151, 1.84666),
    (2.0796, 1.7611, 1.58913),
    (-2.2592, 0.2194, None),
    (INF, 0.7679, 1.51633),  # 10
    (INF, 0.6582, None),
    (INF, 2.1426, 1.51633),
    (INF, -0.018527, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175650A/embodiment-12")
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
