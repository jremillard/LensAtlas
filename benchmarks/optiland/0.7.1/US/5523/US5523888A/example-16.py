"""Zoom lens, 11 elements, 28.8 to 101.9 mm, f/4.3 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d15, d21
    1: (11.5, 3.0, 8.23, 7.442538),
    2: (8.18, 5.48, 3.28, 26.4728),
    3: (0.84, 9.16, 0.89, 52.93716),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.423, -0.0001338, -1.129e-06, -1.539e-08),
    14: (1.573, 1.443e-05, 2.847e-07, 8.847e-10),
}  # fmt: skip


def rows(d5, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (3404.17, 2.3, 1.62004),  # 1
        (-57.38, 0.7, None),
        (-36.48, 1.2, 1.77249),
        (32.86, 2.5, 1.84666),
        (122.84, d5, None),  # 5
        (18.9, 1.0, 1.84666),
        (12.83, 3.7, 1.48749),
        (-30.3, 0.8, None),
        (INF, d9, None),
        (-24.3, 1.0, 1.80518),  # 10
        (-50.4, 0.33, None),
        (-26.42, 6.34, 1.56883),
        (-11.46, 0.3, None),
        (-20.57, 2.4, 1.58312),
        (-14.03, d15, None),  # 15
        (-33.15, 2.8, 1.76182),
        (-17.96, 0.48, None),
        (-28.79, 1.3, 1.804),
        (-191.8, 4.92, None),
        (-14.04, 1.5, 1.71299),  # 20
        (496.93, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5523888A/example-16")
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
