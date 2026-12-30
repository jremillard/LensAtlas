"""Zoom lens, 7 elements, 5.96 to 17.2 mm, f/2.95 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (17.21, 4.16, 2.97),
    2: (7.82, 8.62, 3.01),
    3: (1.99, 15.98, 3.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (7.0, -0.000691, -2.17e-05, -1.16e-06),
    9: (-1.1993, -0.000321, -1.74e-05, -5.19e-07),
    14: (0.0, 0.000417, -1.2e-05, 3.33e-07),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (21.592, 1.0, 1.8044),  # 1
        (7.204, 2.7, None),
        (-60.57, 0.95, 1.741),
        (18.46, 0.15, None),
        (11.096, 2.56, 1.76182),  # 5
        (74.31, d6, None),
        (INF, 0.65, None),
        (16.5505, 2.99, 1.58313),
        (-13.6253, 0.15, None),
        (6.991, 2.81, 1.7859),  # 10
        (-10.484, 0.8, 1.71736),
        (3.968, d12, None),
        (-124.776, 2.19, 1.52542),
        (-9.2341, d14, None),
        (INF, 0.79, 1.54771),  # 15
        (INF, 0.78, None),
        (INF, 0.5, 1.51633),
        (INF, 0.8, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206138B2/example-1")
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
