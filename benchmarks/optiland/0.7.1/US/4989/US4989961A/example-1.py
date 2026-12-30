"""Projection lens for a television tube, 95.4 mm, F/1.08. Optiland 0.7.1.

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
DISTANCE = 1017.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.271e-07, 2.627e-11, -8.761e-14, 1.308e-17),
    11: (0.0, 4.608e-07, 3.594e-10, -2.093e-13, 1.256e-16),
    12: (-1.0, -6.849e-07, 5.611e-10, -4.159e-13, 7.521e-17),
    13: (-0.5, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (95.87, 18.77, 1.589),  # 1
    (348.9, 0.5, None),
    (92.34, 11.0, 1.49),
    (161.02, 6.07, None),
    (1651.22, 5.0, 1.62),  # 5
    (79.23, 18.01, None),
    (85.84, 25.0, 1.697),
    (-63.85, 4.0, 1.62),
    (-245.24, 17.96, None),
    (-1124.63, 11.0, 1.49),  # 10
    (-150.31, 34.0, None),
    (-44.37, 4.0, 1.489),
    (-70.0, 4.7, 1.437),
    (INF, 11.33, 1.54),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4989961A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
