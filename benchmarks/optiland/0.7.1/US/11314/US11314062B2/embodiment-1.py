"""Dot projector lens, 3 lenses, 4.2 mm, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.302, -0.191, 2.41, -13.5, 37.3, -40.6),
    2: (7.476, -0.623, 2.85, -24.6, 86.8, -146.0),
    3: (0.528, -7.85, 25.2, -113.0, 559.0, 0.0),
    4: (-43.158, -2.34, 13.3, -21.4, 9.26, 3.93),
    5: (-82.66, 0.00477, -0.182, 0.335, -0.223, 0.0486),
    6: (-0.229, 0.0402, -0.0461, 0.0222, 0.0399, -0.0148),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.7, 0.482, 1.616),  # 1
    (1.676, 0.66, None),
    (-0.619, 0.17, 1.507),
    (1.06, 0.833, None),
    (9.235, 0.563, 1.616),  # 5
    (-1.13, 0.4, None),
    (INF, 300.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11314062B2/embodiment-1")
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
