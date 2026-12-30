"""Miniature camera lens, 6 elements, 3.82 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.0174, -0.017602, -0.041251, 0.083898, -0.19571, 0.17598, -0.060291, 0.0),
    3: (-21.284, -0.10497, -0.043461, 0.03384, 0.17413, -0.1558, 0.026001, 0.0),
    4: (-46.314, -0.12414, -0.05607, 0.20493, 0.056039, -0.14936, 0.031744, 0.0),
    5: (-54.375, -0.0077413, -0.31641, 0.71063, -0.80904, 0.47997, -0.12389, 0.0),
    6: (-24.903, 0.056321, -0.23412, 0.28028, -0.25523, 0.16084, -0.041813, 0.0),
    7: (0.87863, -0.091202, 0.14683, -0.36827, 0.44797, -0.26309, 0.065169, 0.0),
    8: (-5.0989, -0.14425, 0.057586, 0.02795, -0.082107, 0.057236, -0.014877, 0.0),
    9: (-15.503, -0.049393, -0.072288, 0.11088, -0.08938, 0.037784, -0.0066243, 0.00028586),
    10: (-24.383, -0.032627, -0.035754, -0.052792, 0.11025, -0.067816, 0.019276, -0.0021403),
    11: (-3.8078, -0.062222, -0.0031991, -0.060694, 0.099926, -0.051849, 0.011715, -0.0009947),
    12: (9.7893, 0.042056, -0.26711, 0.30325, -0.16401, 0.047313, -0.0069887, 0.00041724),
    13: (-6.5718, -0.097759, 0.035159, -0.0067687, 0.00031772, 5.6758e-05, -7.0638e-06, 2.2104e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.165, None),  # 1
    (1.925, 0.389, 1.544),
    (3.485, 0.093, None),
    (4.947, 0.456, 1.535),
    (-5.252, 0.05, None),  # 5
    (6.0, 0.24, 1.64),
    (2.053, 0.36, None),
    (2.362, 0.301, 1.64),
    (2.485, 0.444, None),
    (-5.322, 0.743, 1.544),  # 10
    (-0.853, 0.175, None),
    (-6.833, 0.405, 1.535),
    (1.002, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.579, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8724237B2/embodiment-2")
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
