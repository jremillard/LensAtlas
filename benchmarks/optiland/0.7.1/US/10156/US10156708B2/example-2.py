"""Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d16
    1: (9.527, 1.0),
    2: (5.02, 5.097),
    3: (1.263, 9.194),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.4265e-05, 2.0886e-08, -6.0231e-11, 0.0, 0.0),
    2: (-0.434, -1.7137e-05, -1.8297e-08, 5.2501e-11, -7.2535e-13, 0.0),
    10: (-4.9583, 0.0002173, -2.8668e-06, 1.3734e-08, -3.718e-11, 2.243e-13),
    11: (-11.3316, 0.00034203, -2.896e-06, 1.1572e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (22.577, 2.2, 1.53116),  # 1
        (14.075, 10.0, None),
        (-188.832, 1.5, 1.66998),
        (24.297, 9.635, None),
        (40.873, 3.0, 1.76182),  # 5
        (139.605, d6, None),
        (25.064, 4.2, 1.7859),
        (327.769, 10.0, None),
        (INF, 5.284, None),
        (-11.402, 1.2, 1.83441),  # 10
        (-18.611, 1.649, None),
        (-19.682, 1.3, 1.74),
        (62.256, 5.2, 1.59522),
        (-21.779, 0.2, None),
        (146.817, 7.0, 1.497),  # 15
        (-19.569, d16, None),
        (35.463, 4.8, 1.62041),
        (984.815, 6.0, None),
        (INF, 25.75, 1.5168),
        (INF, 3.35, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10156708B2/example-2")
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
