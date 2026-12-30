"""Projection lens, 11 elements, 50 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3664325, 4.574458e-08, -3.507965e-11, 2.388062e-15, 2.247566e-20),
    17: (12.2907, 9.272514e-08, -3.7704e-11, 1.428259e-13, 5.601794e-17),
    18: (21.18076, -4.127061e-07, 2.205876e-10, 6.059036e-14, 6.235547e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (139.093, 8.4, 1.51825),  # 1
    (1883.809, 5.18, None),
    (44.322, 6.0, 1.51825),
    (26.61, 11.06, None),
    (1031.968, 2.21, 1.52555),  # 5
    (28.804, 18.76, None),
    (74.902, 17.33, 1.85503),
    (-372.104, 6.68, None),
    (271.686, 17.77, 1.79013),
    (-25.786, 2.0, 1.76169),  # 10
    (74.081, 4.62, None),
    (-81.511, 4.5, 1.77622),
    (-43.199, 1.49, None),
    (204.097, 4.11, 1.79196),
    (-122.218, 33.6, None),  # 15
    (-48.652, 2.66, 1.62059),
    (293.965, 6.11, None),
    (-406.452, 10.7, 1.68083),
    (-56.325, 0.25, None),
    (243.391, 11.05, 1.77622),  # 20
    (-112.964, 6.7, None),
    (INF, 43.3, 1.51825),
    (INF, 0.08123287, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5099361A/embodiment-5")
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
