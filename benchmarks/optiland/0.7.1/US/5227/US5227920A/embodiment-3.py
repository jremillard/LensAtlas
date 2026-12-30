"""Zoom lens, 6 elements, 39.001 to 63.102 mm, f/4 to 6.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.9458, 14.094383),
    2: (6.2791, 25.534188),
    3: (3.5802, 39.157213),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.077, -3.206e-05, -3.118e-07, -4.991e-09, -3.329e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (14.035, 1.8, 1.713),  # 1
        (31.724, 1.7, None),
        (-15.075, 1.2, 1.744),
        (13.523, 4.3, 1.5186),
        (-13.523, 0.1, None),  # 5
        (60.04, 2.0, 1.56384),
        (-24.231, d7, None),
        (-21.267, 2.1, 1.75692),
        (-14.846, 3.6, None),
        (-9.603, 1.2, 1.713),  # 10
        (-43.484, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5227920A/embodiment-3")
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
