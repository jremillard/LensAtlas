"""Zoom lens, 7 elements, 39.33 to 111.101 mm, f/4.86 to 11.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (13.16, 9.54),
    2: (5.32, 37.52),
    3: (1.63, 74.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (22.136, 0.000118773, 3.52377e-07, 3.25106e-08, -8.02587e-10, 1.02165e-11),
    9: (0.0, -6.55677e-05, -2.79767e-07, -1.38446e-09, -3.26987e-11, 0.0),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 1.35, 1.8061),  # 1
        (50.0, 0.15, 1.5254),
        (75.448, 5.81, None),
        (78.53, 1.6, 1.6727),
        (25.141, 4.26, 1.56384),  # 5
        (-14.064, 1.0, None),
        (INF, d7, None),
        (-81.768, 2.1, 1.52542),
        (-219.349, 1.4, None),
        (-435.411, 3.65, 1.58144),  # 10
        (-39.792, 4.13, None),
        (-10.747, 1.55, 1.72916),
        (-42.695, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-11")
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
