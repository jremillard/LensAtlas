"""Projection television lens with plastic aspheres, 11.81 mm F/3, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (61.47392, 3.488096e-05, -8.556207e-08, 1.233159e-10, -6.151001e-14, -1.239872e-17, 2.221955e-20),
    2: (-2.371598, 3.8106e-05, -1.308669e-07, 2.38922e-10, -1.636992e-13, -1.300786e-18, 3.143226e-20),
    17: (-86.91896, 4.192842e-06, -1.59226e-07, -2.239349e-10, 2.687869e-12, -9.251255e-15, 1.213119e-17),
    18: (-6.846372, 5.081868e-06, -6.216346e-08, -5.053071e-10, 3.187124e-12, -8.53166e-15, 8.608394e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-857.1902, 4.0, 1.491),  # 1
    (839.5905, 0.3465107, None),
    (39.5185, 2.1, 1.804),
    (21.66613, 10.11072, None),
    (519.9764, 4.308265, 1.712995),  # 5
    (31.62875, 13.59448, None),
    (226.9871, 16.99916, 1.816),
    (657.5562, 15.64538, None),
    (35.46391, 3.0, 1.80518),
    (428.4993, 8.782068, None),  # 10
    (INF, 14.91222, None),
    (-22.46445, 1.499389, 1.846658),
    (22.46445, 6.6, 1.804),
    (-57.64896, 2.022524, None),
    (41.30102, 8.0, 1.8042),  # 15
    (-45.14387, 0.3159966, None),
    (79.84504, 2.7, 1.491),
    (-159.4793, 5.05, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.74, 1.471693),
    (INF, 1.558623, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476981B1/embodiment-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
