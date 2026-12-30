"""Zoom projection lens, 12 elements, 17 to 14.4 mm, f/2.36 to 2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d10, d16, d26
    1: (8.074, 4.333, 8.07, 10.612205),
    2: (10.147, 4.904, 5.426, 10.611928),
    3: (12.996, 5.133, 2.348, 10.612037),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.5195, 5.2576e-06, -3.7872e-08, 1.388e-10, -2.698e-13),
}  # fmt: skip


def rows(d6, d10, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (42.039, 3.0, 1.5168),  # 1
        (26.932, 3.506, None),
        (26.305, 4.0, 1.5251),
        (16.0, 12.439, None),
        (74.167, 2.5, 1.5168),  # 5
        (16.595, d6, None),
        (41.038, 5.595, 1.71736),
        (-103.291, 6.792, None),
        (-33.226, 2.467, 1.48749),
        (-23.567, d10, None),  # 10
        (INF, 3.636, None),
        (-27.119, 5.659, 1.48749),
        (-11.369, 1.8, 1.744),
        (-22.87, 0.3, None),
        (-113.106, 4.605, 1.63854),  # 15
        (-21.455, d16, None),
        (-23.121, 2.0, 1.80518),
        (90.453, 1.325, None),
        (-234.75, 5.3, 1.62041),
        (-28.704, 0.3, None),  # 20
        (60.865, 6.041, 1.744),
        (-80.245, 0.3, None),
        (61.671, 4.348, 1.62041),
        (INF, 2.0, None),
        (INF, 21.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545817B2/example-3")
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
