"""Projection lens, 10 elements, 9.188 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.89319, -1.02e-05, 1.57e-08, -9.54e-12, -1.38e-14),
    2: (-0.69065, 7.6e-06, -4.2e-08, -1e-09, -2.4e-12),
    18: (0.0, -3.61e-05, 1.76e-08, 1.36e-09, 7.93e-12),
    19: (-0.72376, -4.99e-06, -8.17e-08, -9.32e-10, 3.46e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (39.44, 7.0, 1.525),  # 1
    (11.394, 13.16, None),
    (-26.66, 1.5, 1.801),
    (26.66, 8.352, None),
    (1000.0, 7.62, 1.834),  # 5
    (-36.68, 0.115, None),
    (28.33, 5.39, 1.8061),
    (1000.0, 13.97, None),
    (INF, 6.416, None),
    (-39.068, 2.54, 1.497),  # 10
    (-11.452, 0.6, 1.72151),
    (108.75, 0.1, None),
    (26.402, 0.6, 1.834),
    (13.452, 4.6, 1.497),
    (-33.24, 1.472, None),  # 15
    (94.26, 2.03, 1.8061),
    (-97.26, 0.14, None),
    (39.35, 6.67, 1.525),
    (-20.952, 4.87, None),
    (INF, 17.0, 1.5168),  # 20
    (INF, 0.65, 1.48749),
    (INF, 1.005, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9690082B2/embodiment-1")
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
