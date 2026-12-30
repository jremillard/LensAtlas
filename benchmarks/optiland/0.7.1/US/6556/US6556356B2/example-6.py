"""Zoom lens, 15 elements, 28.8 to 291 mm, f/3.7 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d23, d30
    1: (1.9625, 30.553, 6.7231, 37.997583),
    2: (33.478, 12.8108, 1.9505, 78.770474),
    3: (57.0396, 2.25, 1.0, 98.447987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (10.0, -4.5487e-07, 2.1606e-10, -3.9147e-11, 1.5643e-13),
    24: (-7.838, 2.0873e-05, -9.373e-08, 3.0772e-10, -4.4141e-13),
}  # fmt: skip


def rows(d7, d16, d23, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (INF, 3.0, 1.5168),  # 1
        (INF, 3.87, None),
        (80.9389, 2.1, 1.84666),
        (54.7509, 8.8, 1.603),
        (-2508.6358, 0.1, None),  # 5
        (75.264, 3.0, 1.72916),
        (107.3062, d7, None),
        (78.8585, 0.3, 1.55281),
        (76.8372, 1.6, 1.83481),
        (18.3941, 7.05, None),  # 10
        (-37.7867, 1.0, 1.804),
        (142.4901, 0.1, None),
        (39.8973, 4.95, 1.84666),
        (-44.5206, 0.95, None),
        (-28.3776, 1.0, 1.755),  # 15
        (255.3427, d16, None),
        (INF, 1.0, None),
        (29.4347, 5.15, 1.497),
        (-93.7525, 0.1, None),
        (31.7222, 4.1, 1.58913),  # 20
        (431.0363, 2.1, None),
        (-44.7999, 1.0, 1.7552),
        (100.8922, d23, None),
        (30.4775, 5.75, 1.58913),
        (-45.816, 2.85, None),  # 25
        (47.0047, 1.1, 1.804),
        (20.4486, 3.2, None),
        (55.9586, 7.45, 1.59551),
        (-13.4318, 1.0, 1.83481),
        (-122.851, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6556356B2/example-6")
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
