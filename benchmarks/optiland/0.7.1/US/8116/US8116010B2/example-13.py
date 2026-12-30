"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d13, d17
    1: (0.812, 0.153, 0.429, -0.000126404),
    2: (0.708, 0.248, 0.438, -0.001389056),
    3: (0.643, 0.313, 0.438, -0.001765688),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-5.11433, -0.104885, 1.35442, -1.33015, 0.131848, 0.046042, 0.682126, -0.158695, 0.254533, -1.43722, 0.567722, 2.74771, -6.67328, 6.88509, -2.56945),
    2: (-0.8645, -0.0564576, 1.16151, 0.29824, -3.14239, 2.36375, 1.13462, -0.571139, -0.997575, 2.55271, -7.18167, 4.75453, -6.72567, 18.9731, -12.3568),
}  # fmt: skip


def rows(d4, d9, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-1.196, 0.209, 1.491),  # 1
        (-1.398, 0.2, None),
        (-2.629, 0.065, 1.4875),
        (0.968, d4, None),
        (2.227, 0.211, 1.7995),  # 5
        (-6.123, 0.627, None),
        (INF, 0.91, None),
        (5.979, 0.132, 1.713),
        (-1.96, d9, None),
        (-1.295, 0.094, 1.8052),  # 10
        (2.581, 0.046, None),
        (-68.16, 0.366, 1.713),
        (-1.463, d13, None),
        (2.071, 0.294, 1.713),
        (-4.225, 0.566, None),  # 15
        (INF, 1.27, 1.5163),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116010B2/example-13")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
