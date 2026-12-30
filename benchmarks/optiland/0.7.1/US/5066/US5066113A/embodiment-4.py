"""Projection lens, 8 elements, 175.58 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, -6.745e-08, 8.949e-12, -7.054e-15, 6.228e-19),
    6: (-0.1473, 2.391e-09, 1.816e-11, -8.81e-15, 1.054e-18),
    12: (-10.9, -9.882e-09, -1.06e-12, -8.317e-15, 7.785e-20),
    13: (47.68, 1.002e-07, -2.191e-11, -4.955e-16, 3.893e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (127.725, 25.0, 1.62286),  # 1
    (210.209, 4.3, None),
    (164.885, 5.0, 1.73432),
    (109.11, 9.2, None),
    (128.0, 30.7, 1.49354),  # 5
    (138.61, 43.4, None),
    (140.352, 44.0, 1.62286),
    (-118.003, 7.0, 1.81265),
    (-182.421, 6.0, None),
    (130.036, 10.0, 1.73432),  # 10
    (109.807, 22.5, None),
    (562.17, 22.0, 1.49354),
    (-642.0, 39.0, None),
    (-80.551, 7.0, 1.62409),
    (INF, 21.0, 1.4349),  # 15
    (INF, 7.0, 1.53604),
    (INF, 0.001994362, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5066113A/embodiment-4")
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
