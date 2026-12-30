"""Miniature camera lens, 6 elements, 3.211 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.15149, 0.012384, 0.024577, -0.031386, -0.0040718, 0.08321, -0.077781, 0.0),
    3: (0.0, -0.022611, 0.14984, -0.15299, 0.034042, 0.038219, -0.063801, 0.0),
    4: (-61.133, -0.069441, 0.082065, 0.044531, -0.16987, 0.064949, 0.026394, 0.0),
    5: (-6.1833, -0.004329, 0.015151, 0.16837, -0.27944, 0.18407, -0.027388, 0.0),
    6: (0.0, -0.018032, -0.052994, -0.0029807, 0.057973, -0.0063453, -0.011773, 0.0),
    7: (-14.75, -0.045566, -0.065716, 0.022167, 0.0043606, 0.023187, 0.0029117, 0.0),
    8: (0.0, -0.093227, -0.0924, 0.066871, -0.04833, 0.030068, 0.0668, -0.044454),
    9: (7.2854, -0.11419, -0.029728, 0.025369, 0.03275, -0.010785, -0.00076372, 0.00024209),
    10: (-4.3941, -0.0613, -0.0062784, 0.10343, -0.049508, -0.0012392, 0.004865, -0.0017179),
    11: (-0.74411, 0.12488, -0.042135, 0.029575, 0.0097893, -0.0045694, -0.0037944, 0.0011848),
    12: (-58.846, -0.15798, 0.093646, -0.065734, 0.038513, -0.01223, 0.0019049, -0.0001158),
    13: (0.0, -0.068112, 0.028612, -0.013764, 0.0044448, -0.00090781, 0.00010236, -4.4718e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.174, None),  # 1
    (1.679, 0.41, 1.535),
    (-22.916, 0.048, None),
    (3.221, 0.25, 1.636),
    (1.448, 0.306, None),  # 5
    (-17.885, 0.385, 1.535),
    (-2.64, 0.048, None),
    (-6.731, 0.332, 1.535),
    (-4.958, 0.213, None),
    (-1.061, 0.25, 1.636),  # 10
    (-1.151, 0.121, None),
    (8.79, 0.797, 1.535),
    (328.651, 0.293, None),
    (INF, 0.21, 1.517),
    (INF, 0.936, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10345558B2/embodiment-5")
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
