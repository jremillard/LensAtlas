"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d19
    1: (0.16, 2.38, 0.88, 0.971707),
    2: (1.52, 1.02, 0.29, 1.566208),
    3: (2.32, 0.22, 1.05, 0.796449),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.002521, -0.03515, -0.0008875, 0.0008008),
    17: (0.1254, 0.01253, 0.01413, -0.0156),
}  # fmt: skip


def rows(d5, d11, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (7.171, 0.1592, 1.80518),  # 1
        (3.192, 0.6688, 1.60311),
        (-18.159, 0.0318, None),
        (2.408, 0.414, 1.6935),
        (5.032, d5, None),  # 5
        (3.487, 0.0796, 1.883),
        (0.966, 0.4051, None),
        (-1.463, 0.0796, 1.60311),
        (1.463, 0.1752, None),
        (2.017, 0.2229, 1.84666),  # 10
        (28.48, d11, None),
        (INF, 0.1911, None),
        (2.539, 0.4936, 1.58313),
        (-3.802, d14, None),
        (5.525, 0.0796, 1.84666),  # 15
        (1.567, 0.5573, 1.58313),
        (-2.347, 0.7484, None),
        (INF, 0.8439, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-29")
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
