"""Wide-angle lens, 8 elements, 15.45 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.77  # no value depends on it

POSITIONS = {  # object distance, d10, d15
    1: (INF, 4.46, 37.5),
    2: (101.0, 3.87, 39.78),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, 2.7663e-05, 7.0178e-08, -4.6659e-10),
}  # fmt: skip


def rows(d10, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (32.58, 1.8, 1.804),  # 1
        (13.73, 0.18, 1.52972),
        (10.829, 9.39, None),
        (26.117, 3.39, 1.62004),
        (143.44, 4.91, None),  # 5
        (39.274, 1.5, 1.83481),
        (8.369, 2.85, None),
        (13.553, 4.39, 1.69895),
        (-8.287, 1.2, 1.804),
        (-43.58, d10, None),  # 10
        (-30.549, 1.62, 1.80518),
        (17.04, 3.65, 1.497),
        (-10.875, 0.52, None),
        (139.65, 1.96, 1.48749),
        (-18.907, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7843651B2/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
