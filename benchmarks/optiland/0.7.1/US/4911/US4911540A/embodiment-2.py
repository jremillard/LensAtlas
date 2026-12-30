"""Zoom lens, 7 elements, 10 to 25 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6, d8, d22
    1: (0.6, 0.8, 16.598, 0.001460184),
    2: (8.928, 1.804, 7.267, 0.001301788),
    3: (15.898, 0.8, 1.3, 0.001567866),
}

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, -0.00010746, -9.7956e-08),
}  # fmt: skip


def rows(d2, d6, d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (31.1543, 3.1, 1.6968),  # 1
        (INF, d2, None),
        (86.9196, 0.9, 1.6968),
        (12.745, 2.1, None),
        (-26.6629, 0.9, 1.6968),  # 5
        (34.5407, d6, None),
        (28.6157, 1.8, 1.84666),
        (INF, d8, None),
        (INF, 1.5, None),
        (10.7294, 5.0, 1.7725),  # 10
        (-16.2366, 0.25, None),
        (-11.4257, 1.0, 1.78472),
        (11.4257, 4.8589, None),
        (28.2322, 4.0, 1.7859),
        (-13.3153, 4.0, None),  # 15
        (INF, 9.4, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 0.9, None),
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),  # 20
        (INF, 0.6, 1.48749),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911540A/embodiment-2")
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
