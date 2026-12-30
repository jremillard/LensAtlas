"""Eyepiece, 4 elements, 1 mm, f/1.984. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 3.0726, 35.434, 10294.0, -29264.0),
    8: (0.0, -0.74764, 16.156, -251.25, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1093, 1.51633),  # 1
    (INF, 0.0328, None),
    (INF, 0.1874, None),
    (0.5155, 0.354, 1.816),
    (5.9527, 0.0877, None),  # 5
    (-1.46, 0.1012, 1.80518),
    (0.3358, 0.1917, None),
    (0.9554, 0.0569, 1.6398),
    (0.3868, 0.2773, 1.788),
    (-0.6534, 0.242, None),  # 10
    (INF, 0.1093, 1.51633),
    (INF, 0.110062, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305147A/embodiment-21")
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
