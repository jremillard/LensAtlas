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
    2: (-1.4451, -0.010037, 0.0074001, -0.0073135, 0.0),
    3: (0.0, -0.0042131, 0.0034938, 0.0013127, 0.0),
    4: (28.7894, -0.0069309, 0.018015, -0.00075585, 0.0),
    6: (-61.1869, 0.030584, -0.0090943, 0.0013737, 0.0),
    7: (-4.7251, -0.0060839, 0.00044494, 0.0015774, 0.0),
    8: (-2.7375, -0.017588, -0.0014478, 0.00074705, -4.888e-05),
    9: (-2.7344, -0.016642, 0.00042423, 7.9273e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (3.419, 0.8507, 1.52542),
    (-6.3823, 0.321, None),
    (-9.4028, 0.6, 1.58423),
    (5.4033, 0.4938, None),  # 5
    (-4.6192, 0.9402, 1.52542),
    (-2.3567, 0.2, None),
    (1.7397, 0.9358, 1.52542),
    (1.4412, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.3085, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-3-lens-table-15")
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
