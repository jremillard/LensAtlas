"""Zoom lens, 10 elements, 7.99 to 58.97 mm, f/2.9 to 3.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (1.0, 26.649, 9.713, 18.074, 0.001211),
    2: (14.842, 12.807, 5.181, 22.606, 0.000506),
    3: (24.86, 2.788, 5.804, 21.982, 0.002901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.1964840852, -1.320198156e-05, -6.449070872e-06, 2.128593676e-07, -4.134684466e-09),
    13: (0.0, 1.545664698e-05, -7.272509553e-06, 2.497520223e-07, -4.531561882e-09),
    18: (-1.3184336782, -0.0004201494996, -2.214633189e-06, -7.30155336e-08, -7.908777967e-11),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (58.1612, 1.5, 1.84666),  # 1
        (33.181, 5.87, 1.48749),
        (-305.0649, 0.1, None),
        (32.6423, 4.16, 1.713),
        (145.0819, d5, None),  # 5
        (-2531.09, 0.91, 1.883),
        (9.6159, 4.32925, None),
        (-24.5502, 0.81, 1.51823),
        (11.221, 2.84, 1.84666),
        (54.4711, d10, None),  # 10
        (INF, 0.5, None),
        (19.4008, 1.8, 1.50869),
        (INF, d13, None),
        (13.6465, 1.8, 1.84666),
        (7.79, 3.75, 1.48749),  # 15
        (-29.1202, 2.49829, None),
        (-6.9234, 1.66, 1.50869),
        (-6.5822, d18, None),
        (INF, 1.05, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6741399B2/embodiment-1")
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
