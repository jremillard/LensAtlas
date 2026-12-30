"""Endoscope objective, 6 elements, 1 mm, f/7.19. Optiland 0.7.1.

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
    3: (0.0, 0.25069, -0.12191, 0.0),
    11: (-1.1864, 0.0021158, -0.0012969, -0.00040633),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2548, 1.7682),  # 1
    (1.8887, 0.3975, None),
    (3.1113, 0.2039, 1.78472),
    (0.6227, 0.3162, None),
    (INF, 1.5387, 1.7725),  # 5
    (INF, 3.4527, 1.7725),
    (-2.5603, 1.4003, None),
    (4.4048, 1.3049, 1.51633),
    (-2.2783, 0.9161, 1.80518),
    (INF, 1.27, 1.56384),  # 10
    (-3.7531, 4.65271, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-4")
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
