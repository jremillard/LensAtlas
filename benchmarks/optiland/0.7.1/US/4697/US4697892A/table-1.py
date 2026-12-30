"""Projection lens for a television tube, 101.1 mm, F/1. Optiland 0.7.1.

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
    2: (1.326, 1.25e-07, -1.9e-11, 4.97e-15, -3.99e-19),
    4: (-0.01, 4.03e-07, 1.16e-10, -1.8e-14, 5.95e-18),
    5: (0.01, -6.48e-09, -1.15e-11, 1.41e-14, -2.49e-18),
    7: (0.01, -4.06e-06, 2.1e-09, -4.4e-13, -1.06e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 9.1, 1.491),  # 1
    (-613.41, 122.0, None),
    (69.79, 26.04, 1.491),
    (233.67, 2.06, None),
    (117.08, 18.0, 1.491),  # 5
    (-232.1, 61.98, None),
    (-51.79, 2.0, 1.491),
    (INF, 2.038704, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-1")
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
