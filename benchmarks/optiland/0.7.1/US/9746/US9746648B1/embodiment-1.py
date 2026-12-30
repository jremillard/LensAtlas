"""Infrared lens, 4 elements, 1.241 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.513, 0.34675, -0.167, 1.002, -4.7244, 7.1116, -3.3428),
    3: (-11.551, 0.73313, 0.13668, -4.1742, 23.873, -76.178, 88.096),
    5: (19.994, 0.35677, -5.443, 46.055, -322.78, 1093.0, -1552.6),
    6: (-1.794, -0.12603, -0.53692, -9.2919, 67.894, -186.45, 182.68),
    7: (-0.56473, 2.4348, -14.208, 74.22, -171.54, 180.39, -38.878),
    8: (-2.0111, -0.46574, -0.91468, 9.2925, -16.59, 9.3225, 1.14),
    9: (-6.5629, 0.37808, -3.9923, 21.204, -66.285, 105.42, -72.418),
    10: (-4.9315, -0.40044, -0.13309, 3.8091, -13.698, 16.729, -7.1563),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.4, None),  # 1
    (-1.191, 0.283, 1.5264),
    (-1.351, 0.324, None),
    (INF, -0.029, None),
    (2.447, 0.59, 1.5264),  # 5
    (-1.275, 0.245, None),
    (-0.466, 0.314, 1.6149),
    (-0.574, 0.03, None),
    (0.716, 0.402, 1.5264),
    (0.814, 0.523, None),  # 10
    (INF, 0.3, 1.51),
    (INF, 0.045, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9746648B1/embodiment-1")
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
