"""Microscope built into a smartphone, 2x, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.072  # no value depends on it
DISTANCE = 0.249  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-4.1, 0.168, 0.00501, -0.00544, -0.00459, -0.000531, 0.0, 0.0),
    4: (-4.1, 0.126, 0.0232, -0.00516, -0.00188, -0.00264, 0.0, 0.0),
    5: (-5.54, 0.211, -0.121, 0.109, -0.0356, -0.000738, 0.00127, 0.0),
    6: (-7.55, 0.294, -0.352, 0.304, -0.146, -0.0209, 0.0453, 0.0),
    7: (-1.09, 0.309, -1.05, 0.382, -5.46, 1.9, 6.41, 0.0),
    8: (-9.88, 0.794, -5.19, 11.3, -11.8, 37.7, -53.4, -112.0),
    9: (1.0, -0.314, 1.42, -0.161, -8.23, -13.1, -245.0, 479.0),
    10: (0.479, 0.785, 3.55, 4.56, -12.2, -454.0, -1720.0, 5460.0),
    11: (1.0, 0.998, 4.93, 3.22, 7.63, 520.0, 2800.0, -51800.0),
    12: (-2.35, 0.149, 2.61, 9.55, 56.5, 128.0, 901.0, 8230.0),
    14: (-2.35, -0.0186, -0.0814, -0.0746, -0.11, -0.0627, -0.11, -0.251),
    15: (1.0, -0.125, -0.154, -0.0252, -0.0149, -0.254, -0.342, 1.58),
    16: (0.479, -0.0981, -0.111, -0.0356, 0.0238, 0.222, 0.209, -0.167),
    17: (1.0, 0.0393, -0.0443, 0.00125, 0.0161, 0.0064, 0.0299, -0.0146),
    18: (-9.88, -0.0992, 0.162, -0.0881, 0.023, -0.0184, 0.00652, 0.00343),
    19: (-1.09, -0.0386, 0.0329, -0.00299, 0.0107, -0.000928, -0.000782, 0.0),
    20: (-7.55, -0.0367, 0.011, -0.00238, 0.000284, 1.02e-05, -5.54e-06, 0.0),
    21: (-5.54, -0.0263, 0.0038, -0.000851, 6.95e-05, 3.6e-07, -1.55e-07, 0.0),
    22: (-4.1, -0.0158, -0.000724, 4.03e-05, 3.68e-06, 1.29e-06, 0.0, 0.0),
    23: (-4.1, -0.021, -0.000157, 4.25e-05, 8.96e-06, 2.59e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.105, 1.52),  # 1
    (INF, 0.501, None),
    (-0.58824, 0.23, 1.53),
    (-0.47393, 0.12, None),
    (-0.48077, 0.187, 1.53),  # 5
    (-0.72993, 0.025, None),
    (0.65359, 0.292, 1.53),
    (0.78125, 0.192, None),
    (11.148, 0.15, 1.63),
    (1.8349, 0.21, None),  # 10
    (15.244, 0.202, 1.54),
    (-1.0384, 0.032, None),
    (INF, 0.186, None),
    (2.079, 0.403, 1.54),
    (-30.488, 0.419, None),  # 15
    (-3.6765, 0.3, 1.63),
    (-22.321, 0.383, None),
    (-1.5625, 0.583, 1.53),
    (-1.3106, 0.05, None),
    (1.4577, 0.373, 1.53),  # 20
    (0.96154, 0.239, None),
    (0.95238, 0.46, 1.53),
    (1.1779, 1.0, None),
    (INF, 0.21, 1.52),
    (INF, 0.497, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12638664B2/embodiment-5")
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
