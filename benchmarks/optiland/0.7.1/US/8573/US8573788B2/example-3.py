"""Projection zoom lens, 15 elements, 23.26 to 39.43 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d12, d14, d17, d25, d31
    1: (3.33, 37.81, 14.13, 34.33, 3.0, 0.51, 7.191302),
    2: (3.33, 6.56, 29.55, 30.21, 11.08, 12.37, 7.042736),
    3: (3.33, 2.71, 5.0, 38.65, 12.2, 31.2, 6.748385),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.19e-06, -3e-08, 8.12e-11, -1.21e-13, 6.36e-17),
    4: (0.0, -1.17e-06, -4.29e-08, 9.41e-11, -1.62e-13, 5.21e-17),
}  # fmt: skip


def rows(d8, d10, d12, d14, d17, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (44.733, 5.3, 1.8061),  # 1
        (22.959, 8.14, None),
        (141.228, 3.65, 1.58313),
        (30.634, 14.8, None),
        (-28.975, 1.75, 1.497),  # 5
        (-100.843, 0.54, None),
        (-242.747, 3.4, 1.80518),
        (-71.436, d8, None),
        (-147.725, 3.7, 1.8061),
        (-63.523, d10, None),  # 10
        (106.121, 2.8, 1.48749),
        (695.425, d12, None),
        (71.148, 3.6, 1.83481),
        (437.97, d14, None),
        (82.379, 3.0, 1.497),  # 15
        (-326.102, 1.26, None),
        (INF, d17, None),
        (-92.508, 1.25, 1.80518),
        (26.201, 7.35, 1.48749),
        (-40.587, 2.06, None),  # 20
        (-26.971, 1.4, 1.83481),
        (89.874, 6.6, 1.51633),
        (-36.904, 0.51, None),
        (110.525, 8.8, 1.497),
        (-35.376, d25, None),  # 25
        (155.701, 6.0, 1.8081),
        (-50.379, 1.8, 1.834),
        (-212.697, 3.1, None),
        (INF, 44.02, 1.51633),
        (INF, 21.0, 1.80518),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8573788B2/example-3")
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
