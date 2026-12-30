"""Miniature camera lens, 2 elements, 1.063 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.053  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.7585, -1.372, 43.24, -708.8, 958.9, 0.0),
    2: (-4.671, 0.4503, -7.088, 645.7, -4539.0, 0.0),
    3: (-22.96, -0.8121, 3.592, -18.82, 23.66, -151.7),
    4: (0.0, -0.1474, -0.9681, 2.097, -0.5612, -12.53),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.524, 0.28, 1.509),  # 1
    (0.874, 0.194, None),
    (0.993, 0.455, 1.509),
    (-3.132, 0.1, None),
    (INF, 0.3, 1.562),  # 5
    (INF, 0.200439, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7852573B2/example-1")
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
