"""Zoom lens, 9 elements, 36.502 to 102.013 mm, f/2.88 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (28.251, 7.114106),
    2: (11.081, 17.34319),
    3: (0.8, 34.45725),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.588739, 1.29321e-07, -6.21585e-10, 8.35106e-12, -2.35341e-14),
    9: (-0.635545, -1.04648e-05, -5.14854e-08, 1.94275e-10, -1.6552e-12),
    15: (-0.312535, 1.82059e-06, -9.8824e-08, 6.6371e-10, -4.1154e-12),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-87.11, 0.8, 1.883),  # 1
        (33.97, 1.781, None),
        (38.217, 3.334, 1.847),
        (242.958, d4, None),
        (20.025, 5.539, 1.56743),  # 5
        (-42.408, 0.8, 1.883),
        (-133.825, 1.26, None),
        (INF, 0.8, None),
        (22.793, 3.373, 1.497),
        (-106.185, 1.692, None),  # 10
        (-57.483, 1.8, 1.883),
        (15.236, 0.1, None),
        (15.335, 7.904, 1.53408),
        (-33.771, 21.829, None),
        (-13.078, 0.8, 1.497),  # 15
        (106.335, 2.938, 1.847),
        (-187.702, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-6")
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
