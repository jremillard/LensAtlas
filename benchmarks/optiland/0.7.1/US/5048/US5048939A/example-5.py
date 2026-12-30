"""Zoom lens, 11 elements, 8.9514 to 50.7 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d21, d23
    1: (0.74, 12.43, 9.25, 4.07, 5.51, 8.222819),
    2: (15.37, 0.51, 6.52, 3.8, 5.78, 8.231959),
    3: (18.1, 2.35, 1.95, 3.4, 6.18, 8.25081),
    4: (0.74, 12.43, 9.25, 4.05, 5.53, 8.225419),
    5: (15.37, 0.51, 6.52, 3.53, 6.05, 8.248194),
    6: (18.1, 2.35, 1.95, 2.75, 6.83, 8.280827),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-17.642, -4.2365e-05, -5.5831e-07, 6.1776e-09, -5.2763e-11),
    21: (-0.7289, -2.1001e-05, 1.5507e-06, -1.1763e-07, 1.883e-09),
}  # fmt: skip


def rows(d5, d10, d12, d15, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (60.45, 0.95, 1.8467),  # 1
        (30.55, 5.12, 1.5891),
        (-96.98, 0.2, None),
        (25.33, 3.21, 1.5891),
        (70.01, d5, None),  # 5
        (23.69, 0.85, 1.7432),
        (10.5, 3.478, None),
        (-16.02, 0.85, 1.7432),
        (11.96, 2.42, 1.8467),
        (-1883.0, d10, None),  # 10
        (-16.14, 0.85, 1.7352),
        (-105.3, d12, None),
        (33.28, 2.48, 1.6968),
        (-21.28, 2.25, None),
        (INF, d15, None),  # 15
        (20.16, 3.21, 1.5891),
        (-28.7, 0.3, None),
        (83.37, 0.9, 1.8052),
        (11.07, 1.61, None),
        (28.88, 3.0, 1.5891),  # 20
        (-19.75, d21, None),
        (INF, 2.76, 1.5231),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5048939A/example-5")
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
