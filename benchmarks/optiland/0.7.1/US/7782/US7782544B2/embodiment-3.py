"""Zoom lens, 7 elements, 5.51 to 15.86 mm, f/2.6 to 4.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (13.38, 3.84, 2.97, 1.653104),
    2: (5.17, 9.7, 2.47, 1.65427),
    3: (0.5, 18.71, 1.53, 1.628975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0131, 0.00029121, 3.8572e-08, 1.0418e-07, -3.4665e-09),
    5: (-0.35341, -3.5794e-05, -5.9201e-06, 6.2449e-07, -9.4779e-09),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (61.211, 1.6, 1.80238),  # 1
        (4.687, 1.76, None),
        (9.061, 2.22, 1.84666),
        (33.467, d4, None),
        (4.807, 1.94, 1.80238),  # 5
        (621.641, 0.52, 1.68893),
        (4.092, 1.8, None),
        (INF, 0.7, None),
        (15.903, 0.45, 1.80518),
        (6.101, 1.6, 1.6691),  # 10
        (-16.805, d11, None),
        (10.37, 1.33, 1.58313),
        (54.046, d13, None),
        (INF, 2.61, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7782544B2/embodiment-3")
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
