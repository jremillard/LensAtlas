"""Zoom lens, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d21
    1: (0.17, 2.55, 0.74, 0.21, 0.661102),
    2: (1.66, 1.07, 0.39, 0.57, 0.6412198),
    3: (2.53, 0.2, 0.74, 0.21, 0.6525328),
}

ASPHERES = {  # surface: K, A4, A6
    12: (-0.927818, 0.00705206, 0.00136874),
    16: (-0.542795, -0.0603199, -0.0230104),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (16.0449, 0.1707, 1.84666),  # 1
        (3.1438, 1.122, 1.72),
        (-19.298, 0.0366, None),
        (3.1937, 0.561, 1.834),
        (10.2575, d5, None),  # 5
        (5.1346, 0.122, 1.883),
        (0.9132, 0.4777, None),
        (-1.1182, 0.122, 1.60311),
        (1.5516, 0.3976, 1.84666),
        (-18.2409, d10, None),  # 10
        (INF, 0.2439, None),
        (1.20746, 0.7976, 1.6691),
        (-62.7628, 0.0366, None),
        (1.8033, 0.122, 1.92286),
        (1.024, d15, None),  # 15
        (1.52963, 0.5, 1.58313),
        (-2.7922, d17, None),
        (10.6906, 0.122, 1.84666),
        (1.926, 0.4268, None),
        (INF, 0.8537, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5751496A/embodiment-3")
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
