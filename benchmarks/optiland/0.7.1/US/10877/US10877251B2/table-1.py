"""Miniature camera lens, 6 elements, 1.027 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.051  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.039846, -0.017346, 0.0026656, -0.00014371, 0.0),
    4: (-0.35527, 0.038726, 0.049947, -0.084321, 0.021002, 0.0),
    5: (0.0, 0.02053, 0.0027199, -0.020777, 0.0083617, 0.0),
    6: (0.0, 0.023762, -0.0078308, -0.0033423, 0.0041325, 0.0),
    8: (0.0, 0.037575, -0.028408, 0.008925, -0.0075764, 0.0),
    9: (0.0, 0.16221, -4.9543e-05, -0.073798, 0.071507, 0.0),
    10: (0.0, -0.075154, 0.10022, -0.10018, 0.060407, 0.0),
    11: (0.0, -0.14508, 0.090501, -0.035652, 0.0063188, 0.0),
    12: (0.0, -0.021899, 0.0032373, 0.00063443, -0.00015993, 0.0),
    13: (-0.44639, 0.062472, 0.0050954, 0.0024616, -0.0013455, 0.00045904),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.23, 1.3, 1.589),  # 1
    (3.65, 2.15, None),
    (1273.127, 0.7, 1.544),
    (1.296, 1.194, None),
    (170.395, 1.1, 1.64),  # 5
    (-3.358, 0.6, None),
    (INF, 0.3, None),
    (3.317, 1.0, 1.544),
    (-1.215, 0.1, None),
    (-1.763, 0.6, 1.64),  # 10
    (2.057, 0.1, None),
    (2.683, 1.72, 1.544),
    (-1.39, 1.039, None),
    (INF, 0.7, 1.5168),
    (INF, 0.3, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10877251B2/table-1")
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
