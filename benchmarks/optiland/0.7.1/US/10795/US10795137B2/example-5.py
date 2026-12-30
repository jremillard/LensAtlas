"""Projection lens for a pocket projector, 7.67 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.712, -0.000909, 5.94e-06, -3.09e-08, -4.78e-11, 2.43e-13),
    2: (-1.56, 0.00127, -3.04e-05, 6.46e-07, -5.25e-09, -1.87e-11),
    3: (0.0, 0.000452, 9.81e-07, 6.64e-09, 5.36e-10, 0.0),
    4: (0.0, 0.000186, 1.85e-07, -1.97e-09, 1.95e-10, 0.0),
    11: (0.0, -0.000366, -6.92e-07, 1.29e-07, 8.91e-10, 0.0),
    12: (0.0, -2.99e-05, 1.01e-06, 1.71e-08, 4.93e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.12, 2.17, 1.525),  # 1
    (3.23, 8.62, None),
    (-8.2, 5.49, 1.525),
    (-13.13, 0.1, None),
    (10.88, 3.46, 1.8),  # 5
    (51.75, 5.82, None),
    (INF, 2.31, None),
    (-11.85, 4.19, 1.497),
    (-4.9, 1.2, 1.921),
    (-7.82, 0.1, None),  # 10
    (-16.12, 4.61, 1.525),
    (-12.03, 0.1, None),
    (30.8, 5.43, 1.497),
    (-13.36, 9.665, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10795137B2/example-5")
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
