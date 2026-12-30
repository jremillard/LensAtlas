"""Zoom lens, 11 elements, 10 to 40 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d11, d21
    1: (1.0, 22.85, 3.829308),
    2: (15.52, 15.48, 3.828093),
    3: (22.78, 0.72, 3.829025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-1.4803, -9.6124875e-06, -1.0790938e-05, 2.9441875e-07, -1.2693965e-08),
    21: (-0.5621, -0.0002373825, -5.5681875e-06, -3.0791016e-07, -7.9271484e-09),
}  # fmt: skip


def rows(d5, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (84.694, 1.0, 1.80518),  # 1
        (37.958, 8.0, 1.62041),
        (-500.0, 0.1, None),
        (36.815, 4.96, 1.666),
        (173.484, d5, None),  # 5
        (-554.81, 1.0, 1.7725),
        (11.416, 3.52, None),
        (-55.561, 1.0, 1.7725),
        (24.419, 0.0, None),
        (17.395, 2.8, 1.80518),  # 10
        (1326.514, d11, None),
        (13.456, 2.0, 1.7725),
        (-1190.2, 6.46, None),
        (-10.467, 1.0, 1.80518),
        (21.233, 0.38, None),  # 15
        (48.326, 3.0, 1.748),
        (-14.443, 3.29, None),
        (23.127, 3.6, 1.6968),
        (-34.62, 9.22, None),
        (8.348, 2.0, 1.49176),  # 20
        (7.774, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-7")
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
