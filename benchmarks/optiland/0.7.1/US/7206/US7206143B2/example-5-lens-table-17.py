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
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-41.1635, -0.028462, -0.0077157, 0.0015796, 0.0),
    4: (0.0, 0.010483, 0.026665, -0.01541, 0.0),
    6: (-321.8313, 0.031497, -0.010491, 0.001591, 0.0),
    7: (-1.2899, -0.0034629, 0.0070928, -0.0015552, 0.0),
    8: (-4.0442, -0.0042765, -0.0011868, 0.00058476, -4.3388e-05),
    9: (-2.6411, -0.014001, 0.0012787, 6.41e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.5817, 0.8893, 1.52542),  # 1
    (-2.8136, 0.2, None),
    (INF, 0.15, None),
    (-514.9818, 0.6, 1.58423),
    (2.6847, 0.4706, None),  # 5
    (-10.4467, 0.9352, 1.52542),
    (-2.7241, 0.2, None),
    (1.8977, 0.9071, 1.52542),
    (1.6446, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.4478, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-5-lens-table-17")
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
