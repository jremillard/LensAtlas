"""Miniature camera lens, 5 elements, 2.954 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.37084, 0.047596, 1.0306, -5.8738, 21.133, -45.409, 56.652, 0.0, 0.0, 0.0),
    4: (4.5387, 0.010291, 3.3694, -22.397, 58.509, 65.7, -329.06, 0.0, 0.0, 0.0),
    5: (-147.55, 0.0077521, -0.57401, 0.96302, -0.70437, 0.098465, -0.01602, 0.064661, 0.06175, -0.044763),
    8: (-12.524, -0.061843, -0.060965, 0.043801, -0.0040477, -0.0084558, 0.0023313, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.881, 0.28, 1.52),  # 1
    (INF, 0.3, 1.52),
    (INF, 0.08, 1.57),
    (1.642, 0.874, None),
    (3.496, 0.108, 1.57),  # 5
    (INF, 0.5, 1.52),
    (INF, 0.175, 1.57),
    (2.298, 0.401, None),
    (INF, 0.5, 1.51633),
    (INF, 0.002, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8368786B2/table-4")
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
