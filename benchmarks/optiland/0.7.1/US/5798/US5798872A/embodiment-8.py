"""Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.8 to 4.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16, d24
    1: (1.43242, 10.61016, 8.71208, 0.90211, -0.006954678),
    2: (7.53979, 4.5028, 6.01416, 3.60003, -0.007331132),
    3: (10.04047, 2.00212, 1.41509, 8.1991, -0.009885067),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.00036075, -1.0505e-06, -6.7194e-08),
}  # fmt: skip


def rows(d2, d7, d10, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (36.2992, 3.0, 1.51633),  # 1
        (-157.825, d2, None),
        (41.8214, 1.0, 1.7725),
        (6.9783, 4.9592, None),
        (-19.684, 1.0, 1.48749),  # 5
        (11.1778, 1.8, 1.84666),
        (24.5817, d7, None),
        (17.7652, 1.3, 1.51633),
        (35.2411, 1.0, None),
        (INF, d10, None),  # 10
        (7.1767, 3.5312, 1.6779),
        (-96.4251, 0.0, None),
        (22.1881, 1.0, 1.84666),
        (6.6315, 0.9544, None),
        (28.0121, 2.2, 1.6968),  # 15
        (-14.4998, d16, None),
        (INF, 4.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.1, 1.51633),
        (INF, 4.22, 1.617),  # 20
        (INF, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 1.1982, None),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798872A/embodiment-8")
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
