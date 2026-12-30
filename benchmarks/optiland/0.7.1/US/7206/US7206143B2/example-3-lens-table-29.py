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
    2: (-0.6179, -0.0053251, 0.0038359, -0.002908, 0.0),
    4: (0.8234, -0.0087197, 0.016416, -0.0014981, 0.0),
    6: (-2244.48, 0.046521, -0.0098281, 0.00098443, 0.0),
    7: (-7.6779, -0.033112, 0.017012, -0.0011825, 0.0),
    8: (-4.1447, -0.0016308, -0.0044703, 0.00093365, -4.9117e-05),
    9: (-3.2493, -0.0088712, -0.0013958, 0.0001941, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.7675, 0.9944, 1.52542),
    (-3.9842, 0.2655, None),
    (-2.9654, 0.6, 1.58423),
    (4.3379, 0.2924, None),  # 5
    (-15.7733, 1.0711, 1.52542),
    (-2.6974, 0.2, None),
    (1.7654, 0.9331, 1.52542),
    (1.5764, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2935, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-3-lens-table-29")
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
