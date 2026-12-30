"""Zoom lens, 12 elements, 19 to 54 mm, f/3.65 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.95  # no value depends on it

POSITIONS = {  # d7, d12, d16, d20
    1: (28.74, 3.64, 12.59, 39.366149),
    2: (9.04, 9.5, 6.73, 51.652141),
    3: (1.72, 15.34, 0.89, 68.445932),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.6377e-05, 2.4342e-08, -1.5364e-11, 2.1684e-13),
    16: (16.882, -1.1191e-05, 0.0, 0.0, 0.0),
    17: (31.566, -3.2797e-05, -6.0249e-08, 9.8569e-10, -1.018e-11),
}  # fmt: skip


def rows(d7, d12, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (110.0, 1.7, 1.5168),  # 1
        (17.2, 0.1, 1.5539),
        (14.913, 9.5, None),
        (-97.315, 1.0, 1.5168),
        (36.219, 1.0, None),  # 5
        (33.516, 2.9, 1.7552),
        (114.806, d7, None),
        (35.379, 3.0, 1.5168),
        (-40.809, 0.1, None),
        (25.811, 3.5, 1.5168),  # 10
        (-29.8, 1.0, 1.7495),
        (82.862, d12, None),
        (INF, 1.78, None),
        (-46.332, 2.0, 1.8503),
        (-14.027, 1.0, 1.804),  # 15
        (62.28, d16, None),
        (69.419, 0.07, 1.5539),
        (69.419, 5.5, 1.603),
        (-14.809, 1.5, 1.8052),
        (-22.287, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10437026B2/example-11")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
