"""Projection lens of three elements for a television tube, 300 mm, F/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, 2.03e-07, -1.27e-11, 1.29e-16, 2.56e-20),
    3: (-1.0, 8.96e-07, -9.61e-11, -2.12e-15, 1.01e-18),
    5: (-1.0, -3.68e-07, 3.66e-11, -1.69e-15, -1.55e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.7, 29.7, 1.491),  # 1
    (-181.5, 34.1, None),
    (-70.9, 4.0, 1.562),
    (225.1, 55.9, None),
    (123.1, 26.8, 1.491),  # 5
    (-221.5, 243.4187, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4163604A/table-1")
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
