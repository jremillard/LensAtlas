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
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.2181, -0.012931, 0.0097714, -0.012065, 0.0),
    3: (0.0, 0.013343, 0.0069215, -0.0085398, 0.0),
    4: (0.0, -0.025854, 0.0079194, 0.0017619, 0.0),
    5: (0.0, -0.032749, -0.014779, 0.0046729, 0.0),
    6: (0.0, 0.080638, -0.02514, 0.002647, 0.0),
    7: (-0.3492, -0.002687, 0.018093, -0.0026323, 0.0),
    8: (-3.5008, -0.016963, -0.0039215, 0.0013806, -9.3729e-05),
    9: (-2.2807, -0.03286, 0.002748, -1.8399e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (4.2226, 0.8904, 1.52542),
    (-3.7513, 0.2, None),
    (32.1671, 0.6, 1.58423),
    (2.0997, 0.3982, None),  # 5
    (143.1654, 1.0976, 1.52542),
    (-3.1397, 0.4638, None),
    (1.6585, 0.8, 1.52542),
    (1.3917, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-7-lens-table-19")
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
