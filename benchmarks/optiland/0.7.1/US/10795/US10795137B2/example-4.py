"""Projection lens for a pocket projector, 7.69 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.708, -0.00107, 7.34e-06, -2.82e-08, -1.92e-10, 6.84e-13),
    2: (-1.57, 0.00114, -3.13e-05, 6.36e-07, -2.93e-09, -4.39e-11),
    3: (0.0, 0.000421, -9.98e-07, 5.84e-08, -2.55e-10, -8.65e-13),
    4: (0.0, 0.000168, -4.97e-07, 2.21e-08, -2.89e-10, 2.62e-12),
    12: (0.0, -0.000556, -8.12e-07, -5.38e-08, 3.13e-09, -1.36e-12),
    13: (0.0, -0.000295, 7.67e-08, 9.76e-09, 7.48e-10, 2.1e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.91, 1.86, 1.525),  # 1
    (3.25, 8.22, None),
    (-8.59, 5.87, 1.525),
    (-15.19, 0.1, None),
    (12.11, 3.4, 1.835),  # 5
    (159.07, 5.6, None),
    (INF, 1.79, None),
    (-11.77, 1.2, 1.532),
    (9.78, 6.04, 1.497),
    (-5.37, 1.2, 1.904),  # 10
    (-8.05, 0.1, None),
    (-29.14, 2.39, 1.525),
    (-19.89, 0.1, None),
    (29.15, 5.5, 1.497),
    (-13.61, 9.791, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10795137B2/example-4")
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
