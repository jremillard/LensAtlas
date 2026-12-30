"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.42 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (25.463, 2.0, 6.0, 5.0, 10.260682),
    2: (11.793, 18.67, 2.777, 8.223, 10.263967),
    3: (2.0, 31.462, 5.813, 5.187, 10.264635),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00022871, -7.5052e-07, -3.9681e-08),
    10: (0.0, -1.9353e-05, -9.6393e-08, -2.4459e-10),
    14: (0.0, -0.00011181, -4.794e-08, -3.7355e-10),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (28.491, 1.5, 1.84666),  # 1
        (18.492, 1.3, None),
        (19.881, 5.0, 1.713),
        (-687.649, d4, None),
        (-34.322, 1.1, 1.7725),  # 5
        (8.45, 3.3, None),
        (18.69, 2.2, 1.84666),
        (54.429, d8, None),
        (INF, d9, None),
        (13.743, 5.5, 1.67),  # 10
        (-103.35, 4.2, None),
        (-27.284, 1.3, 1.80518),
        (22.283, 1.7, None),
        (22.891, 4.3, 1.67),
        (-19.032, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-9")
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
