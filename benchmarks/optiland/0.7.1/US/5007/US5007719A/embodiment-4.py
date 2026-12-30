"""Zoom lens, 8 elements, 18.454 to 28.84 mm, f/3.45 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d15, d22
    1: (0.654, 9.191, 13.051),
    2: (6.24, 1.056, 15.598),
}

ASPHERES = {  # surface: K, A4
    8: (0.0, 7.8326e-06),
    22: (0.0, -3.5872e-05),
}  # fmt: skip


def rows(d7, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.3, None),  # 1
        (INF, 1.0, 1.51633),
        (INF, 3.5, None),
        (INF, 1.0, 1.51633),
        (INF, 0.5, None),  # 5
        (INF, 1.0, 1.79952),
        (INF, d7, None),
        (9.4521, 2.021, 1.51633),
        (-12.4347, 1.3127, 1.54869),
        (54.7151, 0.5, None),  # 10
        (INF, 3.5, 1.54869),
        (INF, 1.0, None),
        (-18.22, 0.8597, 1.6968),
        (6.3742, 1.2921, 1.883),
        (9.3375, d15, None),  # 15
        (INF, 2.827, 1.72916),
        (-21.9151, 0.2, None),
        (32.5576, 2.5, 1.72916),
        (-86.3844, 0.2, None),
        (12.4283, 2.9503, 1.72916),  # 20
        (-65.1394, 0.97, 1.84666),
        (18.0705, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5007719A/embodiment-4")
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
