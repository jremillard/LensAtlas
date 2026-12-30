"""Infrared zoom lens, 4 elements, 14.08 to 39.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 10.6  # um
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d10
    1: (10.706, 31.224, 15.628, 1.411, 17.996),
    2: (28.286, 13.645, 15.623, 1.416, 17.996),
}

ASPHERES = {  # surface: K, A4, A6
    3: (75.4793, 2.32912e-05, 7.25919e-08),
    4: (-100.0033, 3.28211e-05, 3.72487e-08),
    5: (-11.9064, -8.83597e-06, -4.1101e-07),
    6: (-1.4566, -7.53352e-05, -1.59835e-07),
    8: (100.0658, 3.21451e-06, -8.01724e-09),
}  # fmt: skip


def rows(d2, d4, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (146.8796, d2, None),
        (-116.9334, 2.0, 4.0032),
        (83.538, d4, None),
        (29.9322, 3.0, 4.0032),  # 5
        (35.9505, d6, None),
        (49.0, 3.0, 4.0032),
        (157.5165, d8, None),
        (INF, 1.0, 4.0032),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643944B2/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
