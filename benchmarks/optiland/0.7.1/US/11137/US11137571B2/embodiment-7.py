"""Miniature camera lens, 4 elements, 2.61 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2419, -0.010082, -0.013226, 0.0029056, 0.0069244, -0.031481, 0.021629, -0.0051705),
    2: (-3.2904, -0.024608, 0.0020413, -0.024382, -0.014647, -0.010636, 0.050419, -0.025124),
    4: (-33.8623, 0.023108, -0.049641, -0.24065, 0.24119, 0.018248, -0.068138, 0.02298),
    5: (-5.092, -0.072907, -0.036797, -0.11042, 0.17116, -0.21745, 0.12981, 0.014286),
    6: (0.0, 0.078851, -0.10625, 0.10834, -0.23351, 0.17066, -0.079201, 0.015354),
    7: (-12.4622, -0.087334, 0.12519, -0.059275, 0.0085334, -0.0005634, 1.7758e-05, -2.1705e-07),
    8: (-15.9809, -0.016032, -0.65518, 0.8578, -0.48134, 0.14193, -0.021562, 0.0013338),
    9: (-3.9092, -0.20882, 0.046067, 0.032161, -0.023506, 0.0038837, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.6148, 0.6139, 1.62),  # 1
    (3.7759, 0.1356, None),
    (INF, 0.4505, None),
    (2.6204, 0.3444, 1.53),
    (3.3989, 0.2936, None),  # 5
    (22.0369, 0.4955, 1.53),
    (-1.2231, 0.1641, None),
    (-34.1148, 0.26, 1.53),
    (1.389, 0.1824, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.4501, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11137571B2/embodiment-7")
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
