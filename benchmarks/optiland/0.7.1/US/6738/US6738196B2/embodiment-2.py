"""Projection lens, 15 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d16, d18, d28
    1: (0.4911, 0.6199, 0.2453, 0.1994, 0.504184),
    2: (0.3819, 0.503, 0.444, 0.2269, 0.50414),
    3: (0.2917, 0.4535, 0.6359, 0.1747, 0.504059),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.706, 0.04338, -0.01803, 0.09033, -0.1174),
    24: (-0.0521, -0.05831, 0.01762, -0.05089, 0.01821),
}  # fmt: skip


def rows(d7, d13, d16, d18, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (1.617, 0.0845, 1.80519),  # 1
        (1.0123, 0.1228, None),
        (1.5991, 0.0708, 1.51823),
        (0.9573, 0.0041, 1.52771),
        (0.8779, 0.4098, None),  # 5
        (-1.7885, 0.0627, 1.497),
        (2.6608, d7, None),
        (6.4085, 0.2187, 1.83481),
        (-2.8072, 0.0207, None),
        (1.698, 0.0654, 1.51742),  # 10
        (1.8806, 0.2244, 1.497),
        (-7.7673, 0.4632, None),
        (INF, d13, None),
        (6.0155, 0.1592, 1.651),
        (-0.7872, 0.0436, 1.744),  # 15
        (-1.9482, d16, None),
        (-1.3732, 0.0409, 1.54814),
        (3.553, d18, None),
        (-1.091, 0.0518, 1.84667),
        (1.5214, 0.2667, 1.60301),  # 20
        (-1.4344, 0.0408, None),
        (3.6141, 0.2924, 1.834),
        (-1.8215, 0.1121, None),
        (2.2577, 0.0055, 1.52771),
        (2.6177, 0.2063, 1.63854),  # 25
        (-16.6086, 0.0272, None),
        (INF, 0.8724, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6738196B2/embodiment-2")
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
print(json.dumps(out))
