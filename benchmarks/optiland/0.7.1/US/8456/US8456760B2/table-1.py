"""Miniature camera lens, 3 elements, 2.38 mm, f/2.46. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (4.348, -0.1404, -0.3103, 0.7103, -2.1641),
    2: (0.0, 0.0259, -0.2896, 1.8355, -1.6354),
    3: (-0.515, 0.0528, -1.4223, 3.9463, -2.405),
    4: (-2.6641, -0.4343, 0.1695, -0.0071, 0.1008),
    5: (0.0, -0.3171, 0.1164, 0.1188, -0.1543),
    6: (-6.7585, -0.2152, 0.1657, -0.085, 0.0146),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.59, 0.44, 1.53),  # 1
    (59.65, 0.47, None),
    (-1.13, 0.72, 1.53),
    (-0.62, 0.06, None),
    (3.25, 0.52, 1.63),  # 5
    (0.86, 0.85, None),
    (INF, 0.3, 1.52),
    (INF, 0.08, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456760B2/table-1")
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
