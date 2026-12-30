"""Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 4.069. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d22
    1: (1.0, 20.474, 13.221, 6.416, 15.209, 1.98754),
    2: (13.349, 8.125, 9.796, 6.356, 18.694, 1.987528),
    3: (18.974, 2.5, 2.0, 7.516, 25.33, 1.987447),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.8946e-05, 3.2441e-08, -1.609e-09, 1.6631e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (44.5137, 4.4, 1.6968),  # 1
        (137.732, d2, None),
        (23.5602, 1.6, 1.6968),
        (12.0406, 5.7412, None),
        (-54.8255, 1.5, 1.56384),  # 5
        (13.6238, 3.8135, None),
        (16.0196, 2.2, 1.84666),
        (23.3091, d8, None),
        (INF, d9, None),
        (31.13, 6.5179, 1.7725),  # 10
        (-15.0403, 0.1939, None),
        (-13.3787, 0.8893, 1.84666),
        (-65.057, d13, None),
        (-2370.3961, 4.3, 1.49241),
        (-14.2694, d15, None),  # 15
        (INF, 1.14, 1.54771),
        (INF, 0.81, 1.54771),
        (INF, 1.0, None),
        (INF, 1.0, 1.48749),
        (INF, 1.0, None),  # 20
        (INF, 0.8, 1.51823),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7057659B1/example-f")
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
