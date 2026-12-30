"""Projection lens, 5 elements, 1 mm, f/1.4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.22239, 0.052049, -0.97017, 2.0111, -0.055325, -3.3712, 3.5119, -1.2326, 0.02968, 0.017219, 0.0085358, 0.0038754),
    2: (-1.0, -0.21338, -0.065894, 0.26213, -0.8546, 1.9747, 1.8734, -7.4734, 5.2073, -0.32452, -0.19488, -0.10328, -0.050593),
    10: (0.0, 0.0, -0.44542, 0.081728, -0.56982, -0.2679, -0.11405, -0.11762, -0.12791, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -0.31779, 0.18907, -0.60108, -0.096248, 0.0989, 0.098198, 0.070869, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.493, 0.15, 1.491),  # 1
    (0.575, 2.1, None),
    (INF, 0.51, None),
    (1.846, 0.35, 1.8),
    (-8.889, 0.92, None),  # 5
    (-1.138, 0.06, 1.8052),
    (1.827, 0.0, None),
    (1.714, 0.36, 1.713),
    (-1.158, 0.01, None),
    (15.59, 0.3, 1.491),  # 10
    (-1.949, 0.51, None),
    (INF, 1.54, 1.5163),
    (INF, -0.004890121, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8441736B2/comparative-example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
