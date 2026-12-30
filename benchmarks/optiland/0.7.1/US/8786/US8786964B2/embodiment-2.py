"""Miniature camera lens, 3 elements, 2.14 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.15615, -0.20028, 3.8179, -19.847, 35.493, -0.031247, 0.0, 0.0),
    3: (-18.101, -0.16072, -0.30701, 13.662, -135.31, 7.743e-07, 0.0, 0.0),
    4: (-22.14, -0.34201, -0.28057, -5.49, 217.6, -1534.4, 0.0, 0.0),
    5: (-1.0, 0.20123, 2.7838, 2.1356, 2.3746, 12.727, 0.0, 0.0),
    6: (-1.0, -0.94437, 0.46796, 1.1922, -6.0782, -52.099, 108.57, 183.59),
    7: (-3.0247, -0.22536, 0.081289, -0.17465, 0.10234, -0.0053963, -0.043192, 0.018571),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.117, None),  # 1
    (0.676, 0.368, 1.544),
    (5.411, 0.122, None),
    (-2.217, 0.22, 1.64),
    (96.805, 0.238, None),  # 5
    (-30.371, 0.969, 1.544),
    (3.357, 0.2, None),
    (INF, 0.2, 1.517),
    (INF, 0.162, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8786964B2/embodiment-2")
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
