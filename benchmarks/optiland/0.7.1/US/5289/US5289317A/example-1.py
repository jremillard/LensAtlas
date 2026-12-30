"""Zoom lens, 11 elements, 36.13 to 130.6 mm, f/3.6 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d23
    1: (23.11, 8.85, 12.812737),
    2: (7.46, 4.17, 40.459496),
    3: (1.58, 1.19, 78.30805),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.77632e-05, -2.92211e-08, -5.46454e-11, 1.79023e-13),
}  # fmt: skip


def rows(d6, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (82.24, 1.3, 1.816),  # 1
        (33.31, 4.0, None),
        (-166.93, 1.3, 1.7725),
        (37.25, 0.15, None),
        (20.78, 3.3, 1.64769),  # 5
        (65.32, d6, None),
        (191.31, 2.4, 1.497),
        (-40.65, 0.15, None),
        (39.53, 1.83, 1.497),
        (123.79, 0.15, None),  # 10
        (13.99, 4.0, 1.497),
        (152.76, 2.5, None),
        (INF, 1.0, None),
        (-48.19, 2.04, 1.834),
        (15.76, 1.0, None),  # 15
        (28.18, 3.0, 1.56732),
        (-25.02, d17, None),
        (-27.86, 2.7, 1.64769),
        (-16.28, 3.72, None),
        (-15.12, 1.2, 1.804),  # 20
        (-26.35, 2.53, None),
        (-16.27, 1.2, 1.6968),
        (-32.5, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-1")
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
