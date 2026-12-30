"""Zoom lens, 9 elements, 9.271 to 26.189 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 0.8, 11.979, 0.2502827),
    2: (6.49, 1.33, 5.559, 0.2497918),
    3: (11.247, 0.8, 1.332, 0.2500809),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.0329e-06, 2.4324e-07, -1.7558e-09, 6.9383e-12),
}  # fmt: skip


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (35.6256, 1.8, 1.84666),  # 1
        (22.2778, 0.6, None),
        (17.1279, 5.6, 1.6968),
        (-112.6184, d4, None),
        (25.0568, 0.9, 1.6968),  # 5
        (7.1988, 2.6, None),
        (-14.8105, 0.9, 1.6968),
        (13.509, d8, None),
        (16.9942, 2.0, 1.84666),
        (-84.8888, d10, None),  # 10
        (INF, 1.5, None),
        (12.4241, 4.0083, 1.7495),
        (-16.3307, 0.15, None),
        (-12.795, 1.0, 1.84666),
        (13.1953, 1.439, None),  # 15
        (37.593, 3.0, 1.6968),
        (-14.0396, 0.15, None),
        (33.3805, 2.2, 1.6968),
        (-48.7903, 5.4, None),
        (INF, 8.6, 1.51633),  # 20
        (INF, 1.0, 1.51633),
        (INF, 4.0, 1.54771),
        (INF, 0.8, None),
        (INF, 1.7, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
