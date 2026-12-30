"""Zoom lens, 7 elements, 28.93 to 78 mm, f/3.6 to 9.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14
    1: (12.56, 6.422578),
    2: (4.49, 33.814819),
    3: (2.23, 54.535907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9e-05, 8.511e-07, -1.45e-09, 0.0),
    10: (0.0, 6.283e-05, 1.671e-07, 5.504e-10, 4.164e-11),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (32.42, 1.5, 1.51633),  # 1
        (536.58, 1.22, None),
        (-16.84, 1.29, 1.73077),
        (146.52, 2.66, None),
        (370.57, 2.36, 1.48749),  # 5
        (-18.03, 0.5, None),
        (56.8, 3.27, 1.48749),
        (-14.89, 0.5, None),
        (INF, d9, None),
        (-29.76, 0.05, 1.52421),  # 10
        (-100.0, 3.1, 1.62004),
        (-18.12, 3.75, None),
        (-10.4, 1.3, 1.80609),
        (-67.66, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687027A/example-4")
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
