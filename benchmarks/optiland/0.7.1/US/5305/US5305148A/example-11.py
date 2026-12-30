"""Zoom lens, 3 elements, 36.18 to 67.7 mm, f/3.6 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (5.8, 25.6, 5.573069),
    2: (6.32, 14.67, 36.900145),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -9.34e-05, -4.35e-07, -1.31e-08),
    4: (0.0, -1.06e-05, -3.97e-08, 0.0),
    6: (0.0, -1.68e-07, -5.64e-08, 0.0),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (38.28, 1.61, 1.91348),  # 1
        (23.01, d2, None),
        (229.45, 3.08, 1.497),
        (-11.58, 1.03, None),
        (INF, d5, None),  # 5
        (-16.06, 1.7, 1.618),
        (-195.68, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305148A/example-11")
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
print(json.dumps(out))
