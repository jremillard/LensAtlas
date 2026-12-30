"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.7442, -0.017837, -0.0056534, -0.0002954, 0.0),
    4: (0.0, 0.0074894, 0.029077, -0.016418, 0.0),
    6: (-572.4727, 0.025527, -0.0084825, 0.0013034, 0.0),
    7: (-1.8546, -0.0027323, 0.0024305, -0.00030941, 0.0),
    8: (-3.5723, -0.0067489, -0.0020623, 0.00061861, -3.8329e-05),
    9: (-2.5764, -0.012584, 0.000463, 7.13e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.8944, 0.7253, 1.52542),  # 1
    (-4.0192, 0.05, None),
    (INF, 0.15, None),
    (98.0982, 0.6, 1.58423),
    (2.6299, 0.7592, None),  # 5
    (-10.9088, 1.033, 1.52542),
    (-3.0597, 0.2, None),
    (1.7442, 0.9, 1.52542),
    (1.4835, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-4-lens-table-30")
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
