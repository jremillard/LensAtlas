"""Projection lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, 0.0287398, -0.00102343, 0.000173097, -8.55419e-05, 7.0632e-06, -1.7981e-06, 8.63567e-07, -1.45276e-07, 1.03549e-08, -2.72319e-10),
    2: (-1.0, 0.0168641, 0.00521021, -0.000875568, -3.37791e-05, 4.40447e-06, 1.29584e-07, 2.67821e-07, -5.95356e-08, 4.42969e-09, -1.09137e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.437, 1.34, 1.491),  # 1
    (-13.212, 4.6, None),
    (46.534, 0.45, 1.804),
    (2.907, 2.82, None),
    (INF, 5.35, 1.5163),  # 5
    (INF, 0.69, None),
    (14.206, 2.02, 1.8467),
    (-3.305, 0.01, None),
    (-3.368, 0.64, 1.8348),
    (2.054, 0.01, None),  # 10
    (2.058, 1.12, 1.4875),
    (-4.818, 0.64, None),
    (INF, 1.51, None),
    (21.199, 1.28, 1.497),
    (-3.88, 0.11, None),  # 15
    (9.683, 0.32, 1.8467),
    (3.305, 0.01, None),
    (3.316, 1.71, 1.5163),
    (-6.258, 5.26, None),
    (INF, 0.56, 1.4875),  # 20
    (INF, -0.02618677, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8320048B2/example-6")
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
