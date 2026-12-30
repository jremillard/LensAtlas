"""Zoom lens, 12 elements, 9 to 27 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d6, d9, d23
    1: (0.6, 8.097, 8.315, 0.2663849),
    2: (7.074, 3.0, 6.938, 0.2662423),
    3: (12.212, 3.5, 1.3, 0.2662612),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 0.00024822, 1.3801e-05, -4.0685e-07),
}  # fmt: skip


def rows(d4, d6, d9, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (20.672, 1.5, 1.84666),  # 1
        (15.3349, 0.55, None),
        (16.5, 6.0, 1.6968),
        (INF, d4, None),
        (116.0978, 0.9, 1.6968),  # 5
        (9.2964, d6, None),
        (-17.4712, 0.9, 1.6968),
        (13.6071, 1.6, 1.84666),
        (INF, d9, None),
        (INF, 1.5, None),  # 10
        (9.4296, 6.1151, 1.7725),
        (-14.5653, 0.22, None),
        (-10.9767, 0.9, 1.84666),
        (11.6146, 1.0, None),
        (11.2918, 3.2, 1.7495),  # 15
        (-16.3413, 1.0, None),
        (INF, 9.1, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 0.9, None),
        (INF, 0.7, 1.51633),  # 20
        (INF, 0.31, None),
        (INF, 0.6, 1.48749),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4948234A/embodiment-2")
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
