"""Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.8 to 4.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d8, d11, d17, d25
    1: (1.29761, 10.58862, 9.84483, 0.99433, 0.0001382234),
    2: (7.1031, 4.78313, 6.54027, 4.29889, 0.0001397176),
    3: (9.88411, 2.00212, 1.5, 9.33916, 3.76195e-05),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00022891, -2.1934e-06, -7.445e-08),
}  # fmt: skip


def rows(d2, d8, d11, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (30.9414, 3.0, 1.51633),  # 1
        (-405.6934, d2, None),
        (15.1541, 1.0, 1.7725),
        (4.9491, 5.4245, None),
        (-27.8407, 1.1026, 1.72916),  # 5
        (15.5236, 0.3119, None),
        (9.1363, 1.8, 1.84666),
        (14.9186, d8, None),
        (INF, 1.0, None),
        (-23.6198, 1.3, 1.60311),  # 10
        (-11.1802, d11, None),
        (6.9398, 3.46, 1.6779),
        (60.1072, 0.1285, None),
        (19.8796, 1.0, 1.84666),
        (6.3091, 0.8753, None),  # 15
        (22.7725, 2.2, 1.6968),
        (-18.9361, d17, None),
        (INF, 4.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.1, 1.51633),  # 20
        (INF, 4.22, 1.617),
        (INF, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 1.2, None),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798872A/embodiment-9")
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
