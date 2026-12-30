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
    2: (-1.0122, -0.0079574, 0.002572, -0.0039381, 0.0),
    4: (2.3582, -0.004711, 0.011238, -0.00012909, 0.0),
    6: (-58.624, 0.026841, -0.0088928, 0.0013969, 0.0),
    7: (-4.7253, -0.0076461, -0.001213, 0.001534, 0.0),
    8: (-2.1946, -0.018009, -0.0017068, 0.00070113, -4.1845e-05),
    9: (-2.5566, -0.015481, -0.00021682, 0.0001178, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.958, 0.9782, 1.52542),
    (-3.7349, 0.2, None),
    (-4.5007, 0.6, 1.58423),
    (4.2505, 0.5088, None),  # 5
    (-4.9834, 0.992, 1.52542),
    (-2.3461, 0.2, None),
    (1.8807, 0.971, 1.52542),
    (1.5744, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-3")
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
