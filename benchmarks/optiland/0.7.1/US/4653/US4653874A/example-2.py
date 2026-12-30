"""Zoom lens, 15 elements, 1 to 5.95 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d13, d30
    1: (0.098, 2.863, 0.296, 0.195046),
    2: (1.967, 0.726, 0.564, 0.196096),
    3: (2.765, 0.242, 0.249, 0.1977),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.002953, -0.0003669, -1.963e-05),
}  # fmt: skip


def rows(d6, d11, d13, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (7.687, 0.74, 1.6968),  # 1
        (-10.65, 0.09, None),
        (-9.538, 0.17, 1.58349),
        (5.224, 0.01, None),
        (3.07, 0.91, 1.49171),  # 5
        (-12.312, d6, None),
        (5.82, 0.1, 1.7725),
        (1.439, 0.45, None),
        (-1.716, 0.09, 1.6968),
        (2.132, 0.27, 1.84666),  # 10
        (-25.15, d11, None),
        (-2.187, 0.09, 1.6968),
        (-15.366, d13, None),
        (INF, 0.09, None),
        (9.432, 0.44, 1.63854),  # 15
        (-1.97, 0.09, None),
        (2.777, 0.35, 1.60311),
        (-8.218, 0.18, None),
        (-2.171, 0.11, 1.7552),
        (15.171, 0.01, None),  # 20
        (1.86, 0.43, 1.60311),
        (-47.885, 1.47, None),
        (-28.974, 0.13, 1.51633),
        (-3.661, 0.01, None),
        (1.731, 0.24, 1.60311),  # 25
        (17.427, 0.17, None),
        (-1.219, 0.09, 1.80518),
        (-2.446, 0.17, None),
        (INF, 0.52, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653874A/example-2")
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
