"""Miniature camera lens, 5 elements, 1.8143 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -0.001382, -5.94e-05, -2.04e-05, 1.329e-05, -1.48e-06),
    4: (-3.239, 0.002611, -0.0005595, 0.0004714, -9.447e-05, 8.522e-06),
    8: (-0.32, -0.0006592, -0.038, 0.055, -0.044, 0.013),
    10: (4.844, -0.045, 0.047, -0.013, -0.0006034, 0.0008925),
    11: (-0.475, -0.047, 0.061, -0.055, 0.043, -0.015),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.003, 0.996, 1.74),  # 1
    (2.721, 1.602, None),
    (-187.88, 3.283, 1.65),
    (59.08, 2.119, None),
    (4.979, 3.282, 1.63),  # 5
    (-4.979, 0.219, None),
    (INF, -0.089, None),
    (3.45, 1.628, 1.54),
    (-2.594, 0.082, None),
    (-5.665, 0.417, 1.63),  # 10
    (2.632, 1.095, None),
    (INF, 0.21, 1.52),
    (INF, 0.53, None),
    (INF, 0.4, 1.5),
    (INF, 0.2, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009681B2/table-5")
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
