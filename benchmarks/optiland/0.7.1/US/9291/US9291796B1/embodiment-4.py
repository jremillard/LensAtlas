"""Miniature camera lens, 4 elements, 2.496 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-29.3, 1.49, -6.97, 22.3, -38.3, 24.9, 0.0),
    2: (17.0, -0.293, -1.24, 7.07, -12.2, 6.21, 0.0),
    3: (49.1, -0.315, -1.7, 9.15, -14.5, 6.91, 0.0),
    4: (3.71, 0.087, -0.787, 2.89, -3.35, 1.4, 0.0),
    5: (6.86, 0.285, -0.422, 0.688, -0.629, 0.288, 0.0),
    6: (-4.46, -0.238, 0.347, -0.396, 0.417, -0.167, 0.0),
    7: (-0.495, -0.371, 0.136, 0.00469, -0.0108, 0.00154, -1.7e-05),
    8: (-4.78, -0.17, 0.0769, -0.0246, 0.00365, -0.00013, -2.77e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.29429, 0.47, 1.545),  # 1
    (6.92126, 0.044, None),
    (5.15559, 0.24, 1.651),
    (2.54508, 0.397, None),
    (-2.686, 0.594, 1.545),  # 5
    (-0.69671, 0.108, None),
    (2.22429, 0.347, 1.545),
    (0.60901, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.465, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9291796B1/embodiment-4")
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
