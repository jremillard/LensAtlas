"""Projection lens for a pocket projector, 7.92 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-81.8, -0.000162, 4.18e-06, -7.41e-08, 5.9e-10),
    2: (-0.942, -0.000742, 3.84e-05, -1.14e-06, 1.69e-08),
    10: (0.0, -2.65e-05, -5.45e-07, 4.37e-08, 8.35e-11),
    11: (0.0, 0.000314, -6.99e-07, 6.34e-09, 1.27e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.43, 1.41, 1.525),  # 1
    (4.01, 4.14, None),
    (8.61, 3.69, 1.834),
    (-98.59, 2.53, None),
    (INF, 2.02, None),  # 5
    (-7.12, 0.65, 1.517),
    (12.75, 3.88, 1.618),
    (-4.41, 3.15, 1.923),
    (-8.85, 0.72, None),
    (11.47, 5.1, 1.525),  # 10
    (-20.18, 8.703, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10795137B2/example-1")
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
out["TT"] = None  # this program cannot calculate it
print(json.dumps(out))
