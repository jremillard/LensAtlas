"""Miniature camera lens, 6 elements, 1.05 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.003991, 0.00033835, 9.6595e-06),
    4: (-0.27068, -0.020649, 0.0078867, -0.0068378),
    5: (0.0, -0.034699, -0.012735, 0.0055749),
    6: (0.0, 0.010443, 0.0017428, 0.0010943),
    8: (0.0, 0.020555, 0.039139, -0.040377),
    9: (0.0, 0.13558, -0.12554, 0.0021581),
    10: (0.0, -0.046074, -0.10522, -0.032037),
    11: (0.0, -0.1549, 0.021779, -0.024482),
    12: (0.0, -0.030697, -0.016774, 0.0015413),
    13: (0.0, 0.038191, -0.013675, 0.017713),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.476, 1.3, 1.65844),  # 1
    (3.5, 1.902, None),
    (11.914, 0.56, 1.544),
    (1.36, 1.391, None),
    (-3.316, 1.6, 1.64),  # 5
    (-2.052, 0.626, None),
    (INF, 0.1, None),
    (2.883, 1.235, 1.544),
    (-1.533, 0.088, None),
    (-2.308, 0.48, 1.64),  # 10
    (1.498, 0.04, None),
    (1.98, 1.455, 1.544),
    (-1.859, 0.932, None),
    (INF, 1.0, 1.5168),
    (INF, 0.3, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838178B2/table-9")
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
