"""Projection lens, 8 elements, 171.3 mm, f/1.25. Optiland 0.7.1.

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
    5: (-1.0, -6.881e-08, 8.922e-12, -7.087e-15, 6.228e-19),
    6: (-0.1473, 3.704e-09, 1.841e-11, -8.949e-15, 1.054e-18),
    12: (-10.9, -2.981e-08, -5.99e-12, -9.702e-15, 7.785e-20),
    13: (47.68, 8.373e-08, -2.721e-11, -1.961e-15, 3.893e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (126.944, 25.7, 1.62286),  # 1
    (209.934, 2.5, None),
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
    (-642.0, 40.8, None),
    (-80.551, 7.0, 1.62409),
    (INF, 21.0, 1.4349),  # 15
    (INF, 7.0, 1.53604),
    (INF, 0.001204352, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5066113A/embodiment-2")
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
