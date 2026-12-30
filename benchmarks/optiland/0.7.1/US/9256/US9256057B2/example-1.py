"""Projection lens, 12 elements, 16.37 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 2.6e-05, -1.32e-07, -2.44e-09, 2.4e-10),
    15: (4.015223, 7.11e-05, 1.31e-07, -2.09e-08, 5.66e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (189.5887, 2.768826, 1.541),  # 1
    (-189.5823, 0.1, None),
    (47.71453, 1.8, 1.713),
    (19.27645, 5.088189, None),
    (-144.819, 1.8, 1.516),  # 5
    (25.97957, 4.772428, None),
    (-30.99031, 1.2, 1.678),
    (59.44151, 6.658378, None),
    (-453.8342, 4.031445, 1.743),
    (-28.59665, 0.1, None),  # 10
    (28.27968, 3.697535, 1.723),
    (170.7409, 25.39199, None),
    (INF, 3.571922, None),
    (77.42437, 2.446734, 1.515),
    (-25.92515, 0.1112149, None),  # 15
    (169.3135, 4.156581, 1.516),
    (-9.841256, 0.6, 1.785),
    (42.80969, 2.762201, None),
    (-27.1192, 0.8, 1.7),
    (27.11901, 6.498499, 1.497),  # 20
    (-19.36485, 0.1, None),
    (188.5254, 6.544058, 1.847),
    (-23.23343, 1.0, None),
    (INF, 20.0, 1.516),
    (INF, 16.0, 1.589),  # 25
    (INF, 0.65, 1.488),
    (INF, 4.35, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9256057B2/example-1")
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
