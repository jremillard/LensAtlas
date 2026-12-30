"""Zoom lens, 11 elements, 21.42 to 29.48 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d21
    1: (7.07, 3.4, 10.978882),
    2: (4.21, 3.08, 13.992011),
    3: (2.21, 2.75, 17.028965),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -3.64e-06, -3.08e-07, 9.07e-10),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (359.46, 1.39, 1.834),  # 1
        (14.53, 3.25, None),
        (48.81, 1.26, 1.6968),
        (20.87, 1.89, None),
        (19.17, 3.78, 1.80518),  # 5
        (63.71, d6, None),
        (50.13, 3.4, 1.51633),
        (-24.69, 0.25, None),
        (15.73, 4.16, 1.58313),
        (-18.99, 1.13, 1.8061),  # 10
        (70.65, 1.89, None),
        (INF, 1.26, None),
        (29.68, 2.27, 1.51633),
        (-27.29, 1.26, 1.80518),
        (22.3, 1.01, None),  # 15
        (75.19, 3.15, 1.6668),
        (-18.7, d17, None),
        (262.09, 2.52, 1.64769),
        (-39.83, 3.87, None),
        (-10.44, 1.51, 1.713),  # 20
        (-59.56, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5574599A/example-11")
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
