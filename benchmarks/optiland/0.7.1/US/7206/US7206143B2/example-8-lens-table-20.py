"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-45.2051, -0.023064, -0.0083597, -0.006078, 0.0),
    3: (0.0, -0.023436, 0.0012593, -0.00032496, 0.0),
    4: (0.2908, -0.015249, 0.023548, 0.0022143, 0.0),
    5: (0.0, 0.0068533, -0.0033852, -0.0014124, 0.0),
    6: (-14.2402, 0.013445, -0.0024238, -0.0013253, 0.0),
    7: (-1.5908, 0.0021994, -0.0023496, 0.0015856, 0.0),
    8: (-3.1048, -0.012865, -0.0014132, 0.00044014, -2.1379e-05),
    9: (-3.2141, -0.014652, -0.00028983, 0.00010829, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (8.3641, 1.283, 1.51291),
    (-2.2018, 0.6575, None),
    (-1.9227, 0.6, 1.58423),
    (-12.2576, 0.3774, None),  # 5
    (-2.4809, 0.9537, 1.52542),
    (-1.7016, 0.2, None),
    (1.7817, 0.9584, 1.52542),
    (1.5158, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.425, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-8-lens-table-20")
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
