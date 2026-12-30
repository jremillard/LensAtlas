"""Camera lens, 5 elements, 29.1 mm, f/3.6. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    9: (0.0, -0.00488, -0.000446, 0.000154, 4.94e-06, -1.44e-05, 8.56e-07, 4.54e-07, 5.89e-08, 1.53e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2300.0, 4.0, 1.51633),  # 1
    (-100.0, 2.0, None),
    (9.887, 3.0, 1.7725),
    (30.028, 0.93, None),
    (-55.7, 1.0, 1.80518),  # 5
    (15.241, 1.89, None),
    (24.134, 1.9, 1.60342),
    (-24.134, 7.51, None),
    (-5.781, 1.6, 1.49171),
    (-7.75, 10.72452, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5002372A/example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
