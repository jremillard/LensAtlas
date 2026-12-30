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
    2: (-2.5872, -0.015169, 0.0028143, -0.014063, 0.0),
    4: (0.0, 0.094079, 0.0040581, 0.012, 0.0),
    6: (0.0, 0.023924, -0.0038788, -0.00055994, 0.0),
    7: (-3.0771, 0.0061182, 0.015248, -0.0021155, 0.0),
    8: (-3.2033, -0.021148, -0.0028724, 0.0014865, -0.00013246),
    9: (-2.1411, -0.037778, 0.0046337, -0.00022796, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (3.6303, 1.0301, 1.52542),
    (-2.4866, 0.2596, None),
    (-1.5146, 0.6, 1.58423),
    (-68.8423, 0.2, None),  # 5
    (86.4611, 0.85, 1.52542),
    (-2.8323, 0.2, None),
    (1.8538, 0.8686, 1.52542),
    (1.5592, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.6417, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-5")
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
