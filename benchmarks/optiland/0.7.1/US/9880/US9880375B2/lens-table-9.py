"""Zoom lens, 12 elements, 2.85 to 9.82 mm, f/1.4 to 2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.14  # no value depends on it

POSITIONS = {  # d7, d8, d17
    1: (20.98, 8.55, 0.5),
    2: (7.69, 3.27, 3.76),
    3: (0.5, 0.5, 9.82),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -8.83781e-05, -5.35461e-07, 1.44171e-08),
    10: (0.0, 0.000145897, -2.23625e-07, 2.28924e-08),
    17: (0.0, 3.61815e-05, 2.10254e-06, -1.12172e-07),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (46.138, 0.85, 1.816),  # 1
        (7.781, 4.56, None),
        (-51.782, 0.8, 1.497),
        (21.674, 2.61, None),
        (-14.787, 0.8, 1.43875),  # 5
        (12.797, 3.5, 1.6134),
        (-24.117, d7, None),
        (INF, d8, None),
        (11.123, 3.3, 1.59522),
        (-29.815, 0.9, None),  # 10
        (-31.373, 0.8, 1.51633),
        (10.705, 4.2, 1.59522),
        (-16.309, 0.15, None),
        (23.424, 0.8, 1.834),
        (5.425, 4.4, 1.59522),  # 15
        (-7.147, 0.8, 1.6134),
        (115.045, d17, None),
        (33.505, 0.5, 1.734),
        (5.798, 2.5, 1.61272),
        (-89.669, 0.5, None),  # 20
        (INF, 2.0, 1.51633),
        (INF, 2.5, None),
        (INF, 0.5, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9880375B2/lens-table-9")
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
