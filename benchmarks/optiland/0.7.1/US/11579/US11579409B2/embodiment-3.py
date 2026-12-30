"""Infrared lens for driver monitoring with a glass front lens and two plastic lenses, 3 elements, 3.56 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 0.00361, 0.00934, -0.018, 0.024, -0.011),
    3: (0.0, 0.036, 0.048, -0.054, 0.08, -0.021),
    4: (-4.257, -0.173, -0.027, -0.024, 0.09, -0.012),
    5: (-3.782, -0.268, 0.209, -0.181, 0.09, -0.014),
    6: (0.371, -0.141, 0.086, -0.027, 0.00379, -0.000183),
    7: (-6.861, -0.076, 0.031, -0.00613, 0.000246, 2.95e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.21, None),  # 1
    (1.744, 1.25, 1.5835),
    (3.63, 0.78, None),
    (-1.767, 0.79, 1.6176),
    (-0.87, 0.06, None),  # 5
    (3.636, 0.5, 1.6176),
    (1.039, 0.4, None),
    (INF, 0.3, 1.508),
    (INF, 0.38, None),
    (INF, 0.4, 1.508),  # 10
    (INF, 0.125, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11579409B2/embodiment-3")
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
