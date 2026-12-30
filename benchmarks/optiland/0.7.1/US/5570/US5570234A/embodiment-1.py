"""Zoom lens, 6 elements, 3.6 to 12 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d6, d7, d13, d18
    1: (0.8, 10.5558, 6.2418, 1.6065, 0.9981051),
    2: (7.2807, 4.0751, 4.5142, 3.3341, 0.9980932),
    3: (10.3558, 1.0, 1.0, 6.8483, 0.9980939),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00074939, 7.8345e-06, -2.8126e-06),
    8: (0.0, -0.00045665, 3.5705e-06, -1.036e-06),
    12: (0.0, -0.0010513, -0.00011837, 5.9421e-06),
}  # fmt: skip


def rows(d2, d6, d7, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (19.8752, 2.0, 1.48749),  # 1
        (123.5203, d2, None),
        (59.3562, 0.8, 1.7725),
        (3.857, 2.395, None),
        (-24.9968, 2.13, 1.80518),  # 5
        (-13.7018, d6, None),
        (INF, d7, None),
        (5.6016, 3.915, 1.6691),
        (-9.9579, 0.5, None),
        (-8.6062, 0.75, 1.80518),  # 10
        (16.2769, 1.647, None),
        (24.7101, 1.2, 1.6691),
        (-14.1635, d13, None),
        (INF, 2.9, 1.51633),
        (INF, 1.6, 1.54771),  # 15
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5570234A/embodiment-1")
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
