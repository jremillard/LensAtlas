"""Miniature camera lens, 4 elements, 4.608 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.769373396, -0.002536898, -0.012261241, -0.026981607, 0.024703563, -0.024502512),
    3: (3.178393447, -0.021123253, -0.030578332, 0.011072979, -0.001709723, -0.00390471),
    4: (0.0, -0.098939915, 0.008910474, 0.016588865, -0.004314961, 0.003368669),
    5: (-3.875315916, -0.021697245, 0.024025657, -0.000759005, 0.001669814, 0.000960425),
    6: (0.0, 0.023235673, -0.02456513, 0.004566098, 0.002261709, -0.001086173),
    7: (-0.544180791, 0.121669299, -0.054622542, 0.016503186, -0.001067954, -0.000117652),
    8: (-18.15615641, -0.070711947, -0.001487229, 0.00367362, -0.000154773, -9.29292e-05),
    9: (-3.935881495, -0.076327375, 0.020484091, -0.004670838, 0.000627873, -3.94422e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (2.488, 0.925, 1.53116),
    (-3.037, 0.1, None),
    (-28.484, 0.4, 1.58547),
    (2.099, 0.868, None),  # 5
    (-6.334, 1.137, 1.53116),
    (-1.31, 0.15, None),
    (2.066, 0.464, 1.53116),
    (0.872, 0.65, None),
    (INF, 0.35, 1.5168),  # 10
    (INF, 0.855, None),
    (INF, -1.6e-05, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7817356B2/embodiment-1")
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
