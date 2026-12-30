"""Zoom lens, 4 elements, 36.23 to 67.97 mm, f/4.6 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (1.05, 27.95, 6.017042),
    2: (2.45, 12.58, 31.03879),
    3: (10.11, 1.39, 51.85542),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.327e-05, -2.724e-07, 6.725e-08, -1.892e-09),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (29.35, 3.06, 1.497),  # 1
        (-124.48, d2, None),
        (INF, 1.13, None),
        (-10.94, 2.32, 1.64769),
        (-42.26, 3.65, 1.71999),  # 5
        (-11.38, d6, None),
        (-40.44, 1.1, 1.497),
        (110.39, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5087988A/example-4")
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
