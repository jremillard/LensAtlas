"""Zoom lens, 7 elements, 39.1 to 67.9 mm, f/3.6 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11, d13
    1: (11.076, 1.744, 8.926205),
    2: (5.769, 17.036, 8.9178),
    3: (1.741, 37.178, 8.895614),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (8716.3432, -5.02205e-06, 2.24529e-08, -4.92577e-11, 4.10291e-14),
}  # fmt: skip


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.912, 2.25, 1.8503),  # 1
        (61.322, 0.49, None),
        (-52.203, 0.8, 1.68893),
        (12.892, 5.33, None),
        (38.345, 0.75, 1.80518),  # 5
        (20.457, 2.65, 1.713),
        (-22.642, d7, None),
        (-41.015, 3.4, 1.57501),
        (-16.623, 2.67, None),
        (-14.207, 1.3, 1.713),  # 10
        (203.398, d11, None),
        (2934.35, 6.2, 1.491),
        (-44.834, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854683A/example-1")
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
