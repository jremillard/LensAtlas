"""Miniature camera lens, 4 elements, 2.13 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-53.9994, 0.66838, -10.886, 171.36, -2467.5, 23532.0, -141980.0, 518950.0, -1047300.0, 893470.0),
    5: (2.322, -0.35959, -1.5736, 29.519, -321.34, 2205.9, -9326.7, 23438.0, -32118.0, 18436.0),
    6: (-0.0973, -0.41583, 5.2837, 13.346, -229.45, 1494.5, -5736.5, 12980.0, -15917.0, 8197.9),
    7: (-99.0, -2.651, 14.559, -55.23, 169.66, -344.75, 391.43, -145.31, -137.11, 119.07),
    8: (-9.7547, -0.37519, -0.05419, 3.5937, -12.722, 23.828, -27.002, 18.497, -7.0531, 1.1499),
    9: (-2.2613, -0.18435, -0.09034, 0.46813, -0.65136, 0.51036, -0.24584, 0.071764, -0.01164, 0.000803),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.52),  # 1
    (INF, 0.3, None),
    (INF, 0.03, None),
    (1.9396, 0.5243, 1.55),
    (-1.3624, 0.3042, None),  # 5
    (-0.6885, 0.3279, 1.67),
    (-2.9544, 0.1732, None),
    (0.8262, 1.0273, 1.55),
    (1.5324, 0.232, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.316, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11733484B2/table-1")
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
