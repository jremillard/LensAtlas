"""Zoom lens, 13 elements, 6.18 to 46.56 mm, f/1.44 to 2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21, d25
    1: (0.9, 15.656, 5.121, 3.123, 1.168443),
    2: (9.896, 6.66, 2.946, 5.298, 1.169085),
    3: (15.656, 0.9, 6.744, 1.5, 1.168873),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.4603, -8.0521e-05, -2.0619e-07, 5.3912e-09, -5.6085e-10),
    13: (-30.0258, 5.4034e-05, 4.4209e-07, -2.2407e-08, -1.8512e-10),
    20: (0.2111, -0.00020395, 1.1224e-08, -3.9445e-07, 1.1061e-08),
}  # fmt: skip


def rows(d5, d10, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (38.0911, 0.9, 1.84666),  # 1
        (18.9809, 5.45, 1.58913),
        (429.119, 0.15, None),
        (20.9997, 3.9, 1.6825),
        (143.9685, d5, None),  # 5
        (142.0798, 0.75, 1.8061),
        (6.4665, 2.95, None),
        (-10.6069, 0.7, 1.48749),
        (9.4209, 2.0, 1.84666),
        (55.7542, d10, None),  # 10
        (INF, 1.5, None),
        (10.2778, 3.6, 1.6779),
        (-49.8642, 0.25, None),
        (INF, 1.4, 1.49216),
        (INF, 0.25, None),  # 15
        (12.1386, 3.1, 1.56873),
        (-35.9472, 0.4, None),
        (71.0439, 0.7, 1.84666),
        (6.008, d19, None),
        (7.8703, 3.75, 1.58913),  # 20
        (-48.5346, d21, None),
        (INF, 1.6, 1.51633),
        (INF, 0.5, None),
        (INF, 0.6, 1.48749),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5313331A/example-1")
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
