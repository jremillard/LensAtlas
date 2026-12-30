"""Zoom lens, 16 elements, 7.53 to 50.62 mm, f/2.49 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d12, d22, d26, d30
    1: (1.0, 28.057, 1.0, 1.98, 2.026702),
    2: (30.382, 4.668, 6.964, 1.521, 2.040698),
    3: (47.888, 1.0, 4.489, 8.16, 2.05701),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -4.7667e-05, -8.3476e-08, -1.9331e-09),
    20: (0.0, 0.0005264, 3.9582e-06, 7.4569e-08),
}  # fmt: skip


def rows(d5, d12, d22, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (61.849, 1.2, 1.78578),  # 1
        (49.954, 3.953, 1.4931),
        (270.579, 0.1, None),
        (58.704, 2.8, 1.4931),
        (162.001, d5, None),  # 5
        (35.027, 0.8, 1.7545),
        (9.368, 7.57, None),
        (-36.274, 0.8, 1.7545),
        (62.467, 3.501, 1.84831),
        (-17.8, 0.52, None),  # 10
        (-15.004, 0.8, 1.71236),
        (-98.611, d12, None),
        (INF, 0.8, None),
        (12.908, 1.79, 1.85),
        (62.919, 4.104, None),  # 15
        (13.503, 2.925, 1.64205),
        (-14.608, 0.8, 1.84666),
        (9.386, 0.275, None),
        (7.311, 1.352, 1.48853),
        (14.663, 1.488, None),  # 20
        (35.435, 1.462, 1.7985),
        (-37.996, d22, None),
        (25.595, 0.8, 1.81916),
        (10.073, 2.866, None),
        (11.166, 1.263, 1.7985),  # 25
        (13.792, d26, None),
        (33.413, 1.371, 1.84666),
        (145.103, 1.102, None),
        (INF, 3.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404561B1/example-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
