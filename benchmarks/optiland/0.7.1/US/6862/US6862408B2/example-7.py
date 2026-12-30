"""Zoom lens, 9 elements, 3.774 to 10.881 mm, f/2.97 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

POSITIONS = {  # d6, d14, d17
    1: (21.54, 1.2, 1.2),
    2: (9.26, 5.77, 1.1),
    3: (1.9, 11.87, 1.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.662, 3.24127e-06, -1.03867e-09, 1.21579e-09, -2.40782e-10),
    8: (-0.798, -9.6286e-05, 1.4238e-06, -2.2015e-07, 2.0882e-09),
}  # fmt: skip


def rows(d6, d14, d17):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (30.082, 1.4, 1.58913),  # 1
        (12.719, 3.66, None),
        (24.428, 1.5, 1.6935),
        (5.93, 3.42, None),
        (11.043, 2.93, 1.84666),  # 5
        (18.335, d6, None),
        (INF, 1.6, None),
        (31.458, 1.31, 1.7725),
        (-40.051, 0.1, None),
        (6.689, 3.0, 1.79952),  # 10
        (1112.11, 0.75, 1.84666),
        (5.112, 1.98, None),
        (-105.042, 1.71, 1.6968),
        (-13.133, d14, None),
        (12.617, 3.04, 1.51633),  # 15
        (-15.1, 0.8, 1.78472),
        (-24.333, d17, None),
        (INF, 0.8, 1.51633),
        (INF, 1.44, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.7, 1.51633),
        (INF, 1.2, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6862408B2/example-7")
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
