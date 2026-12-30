"""Zoom lens, 17 elements, 28.8 to 77.49 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d20, d30
    1: (48.37, 1.82, 10.45, 47.539755),
    2: (14.88, 11.82, 6.0, 52.344378),
    3: (2.28, 21.82, 1.56, 57.142388),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -1.67796e-07, -1.68935e-09, -1.43301e-12),
}  # fmt: skip


def rows(d8, d14, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (90.226, 2.0, 1.7725),  # 1
        (38.296, 9.0, None),
        (-461.888, 4.5, 1.69895),
        (-96.235, 0.12, None),
        (-179.098, 1.8, 1.7725),  # 5
        (59.711, 1.7, None),
        (39.696, 2.9, 1.84666),
        (48.254, d8, None),
        (61.886, 1.5, 1.84666),
        (36.536, 7.0, 1.713),  # 10
        (-92.015, 0.1, None),
        (43.139, 5.5, 1.7725),
        (-469.393, 1.5, 1.84666),
        (129.333, d14, None),
        (INF, 1.0, None),  # 15
        (805.385, 4.1, 1.84666),
        (-23.912, 1.1, 1.7725),
        (56.787, 2.8, None),
        (-32.304, 1.1, 1.83481),
        (-279.112, d20, None),  # 20
        (-61.974, 1.2, 1.84666),
        (82.543, 3.8, 1.713),
        (-34.909, 0.1, None),
        (49.546, 1.8, 1.76182),
        (39.572, 3.5, None),  # 25
        (-706.308, 2.8, 1.6968),
        (-64.519, 0.1, None),
        (77.104, 4.8, 1.713),
        (-104.361, 1.4, 1.84666),
        (-193.661, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576890A/example-4")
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
