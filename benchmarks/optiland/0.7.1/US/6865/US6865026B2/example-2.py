"""Zoom lens, 5 elements, 6.01 to 12.077 mm, f/2.8 to 4.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (8.7, 4.3, 3.16, 0.9837543),
    2: (5.12, 9.42, 1.61, 0.9817809),
    3: (1.46, 14.34, 0.37, 0.9744065),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00124207, -1.46468e-05, 3.63201e-06, 0.0),
    6: (0.0, 0.00114608, -2.9836e-05, 6.98137e-06, 0.0),
    8: (0.0, -0.00123629, -0.00010145, 6.25603e-06, -1.13189e-06),
    9: (0.0, -0.000548829, -8.02445e-05, 1.81128e-07, -4.99203e-07),
    13: (0.0, 0.000776316, 9.12348e-08, -1.7408e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 1.0, 1.497),  # 1
        (7.168, 2.16, None),
        (INF, 12.5, 1.7859),
        (INF, 0.1, None),
        (13.35, 1.2, 1.58423),  # 5
        (14.266, d6, None),
        (INF, 0.5, None),
        (5.505, 2.42, 1.7433),
        (-17.881, 0.13, None),
        (11.191, 0.95, 1.78472),  # 10
        (3.725, d11, None),
        (-92.855, 1.74, 1.51633),
        (-8.024, d13, None),
        (INF, 1.44, 1.54771),
        (INF, 0.8, None),  # 15
        (INF, 0.8, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6865026B2/example-2")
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
