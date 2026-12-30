"""Zoom lens, 7 elements, 6.42 to 18.49 mm, f/2.31 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13, d17
    1: (13.62838, 1.84065, 2.85247, 3.98922, 0.50005),
    2: (6.55176, 4.01071, 3.85195, 4.31057, 0.49998),
    3: (2.97274, 7.85352, 5.22392, 3.46097, 0.49996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.6227, 0.0, 3.3561e-06, -1.554e-09, 0.0),
    3: (-0.5547, -9.9336e-06, 6.6953e-06, 9.6741e-08, 0.0),
    5: (-1.8589, -0.00032115, -2.1569e-05, -9.086e-07, 0.0),
    6: (-8.6329, -0.00035, -9.1033e-06, -7.6128e-07, 0.0),
    7: (0.1074, 0.0001449, 1.5895e-05, 7.9815e-07, 4.1284e-09),
    10: (0.0, -0.00043432, -3.9156e-05, 1.301e-06, 0.0),
    12: (0.0, -0.00021377, 2.2393e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-25.4905, 0.8, 1.7432),  # 1
        (8.246, 0.6848, 1.75),
        (15.7873, d3, None),
        (INF, 0.3, None),
        (7.8777, 1.8441, 1.83481),  # 5
        (-15.9558, 0.0791, None),
        (9.365, 1.7013, 1.83481),
        (-14.1273, 0.4, 1.8081),
        (4.5576, d9, None),
        (-37.4717, 0.5, 2.0),  # 10
        (15.5, d11, None),
        (103.2252, 1.38, 1.92),
        (-9.6, d13, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7535652B2/embodiment-3")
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
