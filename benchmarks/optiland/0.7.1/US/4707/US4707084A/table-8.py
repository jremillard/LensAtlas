"""Projection lens for a television tube, 77.905 mm, F/1.13. Optiland 0.7.1.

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
    2: (0.01, 3.61e-07, -9.96e-11, 6.12e-14, -5.98e-18),
    3: (-1.0, 2.6e-07, 4.62e-11, 1.28e-13, -6.85e-17),
    4: (0.01, 8.94e-07, 3.32e-10, 4.58e-14, -5.42e-17),
    7: (-1.0, -7.08e-06, 5.52e-09, -5.52e-12, 1.36e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1125.147, 6.243, 1.491),  # 1
    (241.451, 28.374, None),
    (57.144, 22.655, 1.491),
    (-738.941, 14.932, None),
    (358.66, 18.726, 1.613),  # 5
    (-90.673, 46.54, None),
    (-42.831, 2.0, 1.491),
    (INF, 7.030564, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707084A/table-8")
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
