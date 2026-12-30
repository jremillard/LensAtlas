"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.1319, 0.12073, -0.57355, 0.47588),
    3: (-2.7037, -0.11923, -0.011957, 0.012911, -0.011746),
    4: (11.3677, 0.04287, -0.051596, 0.026728, -0.00052315),
    5: (-8.2739, -0.012967, 0.025993, -0.017965, 0.0039816),
    6: (0.0, -0.14779, 0.12039, -0.036583, 0.0026587),
    7: (-1.0468, -0.017573, -0.011577, 0.011866, -0.0023216),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-8.9282, 1.4402, 1.52542),
    (-0.7917, 0.2808, None),
    (-5.1048, 0.6, 1.70514),
    (1.1356, 0.4673, None),  # 5
    (10.6525, 1.2427, 1.65156),
    (-2.0845, 0.75, None),
    (INF, 1.0, 1.51633),
    (INF, 0.4096, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-4-lens-table-14")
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
