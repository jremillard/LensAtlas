"""Zoom lens, 6 elements, 4.539 to 12.901 mm, f/2.54 to 4.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d15
    1: (10.23627, 5.18649, 1.35264),
    2: (3.79486, 10.56797, 1.35528),
    3: (1.5, 16.02634, 1.35529),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0018236, 2.4632e-05, -1.0007e-05),
    6: (0.0, -0.0010581, -2.1424e-05, -2.7764e-06),
}  # fmt: skip


def rows(d4, d10, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (105.4577, 0.7, 1.7432),  # 1
        (3.9727, 2.0, None),
        (7.8813, 1.8, 1.84666),
        (15.2512, d4, None),
        (INF, -0.2989, None),  # 5
        (4.1711, 2.4, 1.7432),
        (14.0, 0.5, 1.84666),
        (4.0392, 0.4, None),
        (17.9917, 1.3, 1.6968),
        (-9.036, d10, None),  # 10
        (10.0255, 1.4, 1.48749),
        (INF, 0.6, 1.48749),
        (INF, 1.8, None),
        (INF, 0.6, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7403329B2/embodiment-1")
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
