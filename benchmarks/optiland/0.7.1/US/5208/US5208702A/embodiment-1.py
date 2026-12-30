"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.026364, 0.022972, -0.0024589, -0.00015767),
    8: (0.0, -0.31167, 0.031984, 0.0036913, -0.00067621),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.9528, 0.3583, 1.51633),  # 1
    (0.8818, 0.9849, None),
    (-20.9482, 1.1354, 1.84666),
    (-2.2149, 0.0671, None),
    (INF, 1.4493, None),  # 5
    (3.9822, 0.2158, 1.84666),
    (2.0462, 1.1098, 1.58913),
    (-26.5803, 0.1013, None),
    (4.3309, 0.6529, 1.51633),
    (INF, 1.1943, 1.54814),  # 10
    (INF, 0.3185, 1.52287),
    (INF, -0.05667519, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5208702A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
