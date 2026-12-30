"""Miniature camera lens, 4 elements, 4.532 mm, f/2.83. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-0.8385, -0.002915, 0.03578, -0.02369, -0.02004, 0.1084, -0.105, 0.007265, 0.02939),
    2: (-98.0, 0.0204, -0.03325, 0.06091, -0.03524, -0.009887, -0.09646, 0.1025, 0.01835),
    3: (-22.62, -0.005563, 0.05508, -0.07271, 0.07239, -0.1152, -0.03895, 0.1935, -0.07363),
    4: (-2.036, 0.02608, -0.05864, 0.2063, -0.1591, -0.05602, 0.0658, 0.0922, -0.05941),
    5: (8.851, -0.003426, -0.04252, 0.03177, 0.05417, -0.0812, -0.008275, 0.05353, -0.02186),
    6: (-48.25, -0.2051, 0.01747, 0.08064, -0.02655, -0.01453, 0.005168, 0.00769, -0.003104),
    7: (-90.0, -0.1823, -0.02695, -0.008447, 0.01818, 0.01097, -0.002722, -0.001256, 0.0001482),
    8: (-8.71, -0.1022, 0.03326, -0.02904, 0.02459, -0.01466, 0.00214, 0.001417, -0.0004323),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.753, 0.7, 1.531),  # 1
    (99.176, 0.085, None),
    (9.927, 0.44, 1.614),
    (2.943, 0.997, None),
    (-20.466, 0.767, 1.531),  # 5
    (-2.421, 0.6, None),
    (-4664.872, 0.491, 1.51),
    (1.642, 0.5, None),
    (INF, 0.145, 1.516),
    (INF, 0.287, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116014B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
