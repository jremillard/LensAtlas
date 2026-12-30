"""Zoom lens, 12 elements, 24 to 58 mm, f/4.18 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d21, d25
    1: (3.22, 5.73, 14.63, 6.453915),
    2: (10.7, 5.07, 5.82, 25.43536),
    3: (20.24, 2.46, 0.26, 49.857886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -4.5051e-08, -6.8995e-09, 1.8936e-11, -4.2977e-14),
    24: (0.0, 6.9639e-06, -2.803e-08, 2.01e-10, -7.7743e-13),
}  # fmt: skip


def rows(d4, d11, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (76.619, 1.6, 1.834),  # 1
        (24.698, 16.5, None),
        (42.039, 7.68, 1.603),
        (-58.489, d4, None),
        (-44.3626, 1.4, 1.81554),  # 5
        (20.0947, 0.85, None),
        (26.467, 3.85, 1.80518),
        (-78.313, 6.167, None),
        (32.2582, 2.15, 1.6968),
        (81.507, 1.1, None),  # 10
        (INF, d11, None),
        (-289.406, 1.25, 1.834),
        (24.597, 0.2, None),
        (26.746, 4.85, 1.51728),
        (-19.7882, 0.2, None),  # 15
        (173.823, 3.25, 1.734),
        (-33.26, 1.383, None),
        (-18.835, 1.25, 1.7847),
        (-157.482, 0.354, None),
        (398.704, 4.0, 1.617),  # 20
        (-21.808, d21, None),
        (-32.9125, 3.55, 1.84666),
        (-21.169, 3.0, None),
        (-18.2255, 1.55, 1.726),
        (91.062, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5170292A/embodiment-1")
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
