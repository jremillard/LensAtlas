"""Zoom lens, 9 elements, 5.8 to 32.4 mm, f/2.88 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.29  # no value depends on it

POSITIONS = {  # d3, d9, d15, d21
    1: (0.4, 15.35, 5.48, 1.263731),
    2: (13.9, 2.35, 10.18, 3.276831),
    3: (16.09, 0.89, 14.87, 1.851401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1597240.0, 1.42828e-06, -1.81062e-09, 0.0, 0.0),
    11: (-0.744163, -7.95191e-05, -1.11603e-06, 1.05448e-06, -5.43135e-08),
    12: (0.0, 0.000167249, 1.30557e-05, -6.14383e-07, 0.0),
    16: (0.0, 4.36404e-05, 2.71512e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (25.537, 0.8, 1.84666),  # 1
        (18.301, 3.0, 1.696797),
        (73177.959, d3, None),
        (39.338, 0.65, 1.882997),
        (6.395, 2.8, None),  # 5
        (-17.35, 0.6, 1.48749),
        (17.191, 0.6, None),
        (12.713, 1.7, 1.84666),
        (78.231, d9, None),
        (INF, -0.4, None),  # 10
        (7.233, 2.3, 1.58913),
        (-18.161, 0.1, None),
        (4.88, 1.7, 1.48749),
        (11.832, 1.1, 1.84666),
        (3.525, d15, None),  # 15
        (10.58, 2.0, 1.7433),
        (72.11, 1.38, None),
        (INF, 0.36, 1.51633),
        (INF, 0.36, None),
        (INF, 0.58, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7193790B2/example-2")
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
