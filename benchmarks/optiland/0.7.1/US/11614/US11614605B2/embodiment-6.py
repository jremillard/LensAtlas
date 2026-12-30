"""Infrared lens with four plastic lenses, 4 elements, 3.4 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.3151, -0.011353, -0.0011097, -0.0026549, -0.0034945, 0.00040545, 0.00040444, -0.00026816),
    3: (-0.5798, -0.036068, -0.018592, 0.0041519, -0.0050545, -0.00043381, 0.00058674, 0.00012492),
    4: (-1.0557, -0.039301, 0.041705, -0.12779, 0.13117, -0.088422, 0.033044, -0.0054752),
    5: (3.6767, -0.0044592, -0.027933, 0.0077623, -0.019283, 0.0088257, -0.00010783, -0.00054014),
    6: (-22.047, -0.021105, -0.0020722, 0.053671, -0.11175, 0.086921, -0.03203, 0.0045547),
    7: (-1.4112, 0.097568, -0.0999, 0.096277, -0.074387, 0.03511, -0.0086355, 0.00088343),
    8: (-12.975, -0.049282, -0.0056475, 0.0056999, 0.00046539, -0.00072354, 0.0001442, -9.0347e-06),
    9: (-5.2993, -0.02393, -0.0096844, 0.0079582, -0.002514, 0.00041467, -3.6082e-05, 1.3135e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.245, None),  # 1
    (2.208, 0.426, 1.62),
    (3.11, 0.406, None),
    (3.187, 0.519, 1.62),
    (8.699, 1.018, None),  # 5
    (-3.647, 0.533, 1.62),
    (-1.362, 0.066, None),
    (2.911, 0.649, 1.62),
    (1.156, 0.829, None),
    (INF, 0.3, 1.51),  # 10
    (INF, 0.15, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11614605B2/embodiment-6")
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
