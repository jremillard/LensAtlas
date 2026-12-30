"""Zoom lens, 12 elements, 3.33 to 31.62 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d11, d13, d19, d26
    1: (0.6, 18.77, 7.88, 0.75, 1.18574),
    2: (11.04, 8.33, 5.87, 2.76, 1.19905),
    3: (17.37, 2.0, 6.16, 2.47, 1.1978),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.58731, 2.8703e-06, 4.9911e-05, -1.3085e-05, 1.2928e-06, -4.7637e-08),
    12: (0.0, -0.00058227, 3.68e-05, -3.0895e-06, 1.0128e-07, 3.78e-09),
    13: (0.0, -0.00061004, 5.175e-05, -4.6951e-06, 2.121e-07, 0.0),
    17: (-1.5124, -0.00025472, 2.5912e-06, -9.8164e-08, 1.9181e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d19, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (37.8, 1.2, 1.84666),  # 1
        (23.129, 5.4, 1.497),
        (-163.0, 0.2, None),
        (20.034, 2.9, 1.72916),
        (54.78, d5, None),  # 5
        (48.107, 0.5, 1.883),
        (5.604, 3.2, None),
        (-7.391, 0.05, 1.51313),
        (-7.776, 0.75, 1.6968),
        (12.152, 1.6, 1.84666),  # 10
        (-21.786, d11, None),
        (27.563, 1.7, 1.68893),
        (-80.0, d13, None),
        (-12.843, 0.86, 1.84666),
        (28.447, 1.8, 1.6968),  # 15
        (-13.65, 0.2, None),
        (13.19, 0.05, 1.51313),
        (12.758, 2.75, 1.58313),
        (-12.758, d19, None),
        (INF, 0.2, 1.5488),  # 20
        (INF, 0.75, 1.51633),
        (INF, 0.45, None),
        (INF, 13.3, 1.51633),
        (INF, 0.45, None),
        (INF, 0.7, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215485B2/example-1")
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
