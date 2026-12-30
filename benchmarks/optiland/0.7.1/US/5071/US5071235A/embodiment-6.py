"""Zoom lens, 4 elements, 40 to 60 mm, f/5.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (21.0, 9.234711),
    2: (10.79, 33.6402),
}

ASPHERES = {  # surface: K, A4, A6
    3: (2.175, -3.1099e-05, -4.59059e-07),
    6: (-8.43173, -0.000263761, 2.202e-06),
}  # fmt: skip


def rows(d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (17.319, 2.5, 1.7725),  # 1
        (38.664, 1.6, None),
        (-39.986, 1.5, 1.587),
        (25.689, 5.0, None),
        (49.128, 2.0, 1.492),  # 5
        (-15.168, d6, None),
        (-21.072, 1.5, 1.51633),
        (400.0, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5071235A/embodiment-6")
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
print(json.dumps(out))
