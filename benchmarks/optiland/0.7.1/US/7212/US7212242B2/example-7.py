"""Zoom lens, 4 elements, 5.5 to 22 mm, f/2.84 to 5.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d9
    1: (23.03, 9.02),
    2: (8.67, 13.72),
    3: (1.49, 23.11),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000690799, -1.17782e-05, 4.88182e-08),
    2: (0.0, -0.000406939, 4.52557e-05, -1.51312e-06),
    3: (0.0, -0.00103153, 2.22306e-05, -2.57487e-07),
    4: (0.0, -0.00055636, 4.49314e-06, 1.08906e-08),
    6: (0.0, -0.000580555, -3.39765e-06, -2.44132e-06),
    7: (0.0, 0.00225406, -0.000280904, 1.27498e-05),
    8: (0.0, 0.00285554, -0.000215203, 8.69324e-06),
    9: (0.0, 0.00348116, 3.63247e-06, 1.69137e-05),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-79.529, 1.2, 1.883),  # 1
        (6.338, 2.02, None),
        (9.087, 2.14, 1.84666),
        (25.643, d4, None),
        (INF, 0.8, None),  # 5
        (4.591, 3.76, 1.497),
        (-19.255, 0.0, None),
        (13.328, 0.8, 1.84666),
        (6.34, d9, None),
        (INF, 1.44, 1.54771),  # 10
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),
        (INF, 1.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212242B2/example-7")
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
