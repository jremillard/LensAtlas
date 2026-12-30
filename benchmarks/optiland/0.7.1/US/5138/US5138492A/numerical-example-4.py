"""Video lens, 10 elements, 1 to 7.6 mm, f/1.8 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.14, 2.4, 1.0, 0.7477005),
    2: (1.51, 1.03, 0.4, 1.344834),
    3: (2.32, 0.22, 1.0, 0.7394953),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.0356869, -0.00590038, -0.00352625),
    17: (0.0, -0.0194325, 0.00479339, -0.119216),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (5.6144, 0.157, 1.80518),  # 1
        (2.9617, 0.8477, 1.56384),
        (-10.6757, 0.0314, None),
        (2.3026, 0.3061, 1.6968),
        (3.6017, d5, None),  # 5
        (2.8047, 0.0785, 1.883),
        (0.9418, 0.5207, None),
        (-1.077, 0.0785, 1.51633),
        (1.4881, 0.2826, 1.84666),
        (7.7008, d10, None),  # 10
        (INF, 0.1884, None),
        (1.89563, 0.471, 1.58313),
        (-8.0704, d13, None),
        (2.1974, 0.0785, 1.84666),
        (1.0608, 0.0408, None),  # 15
        (1.2237, 0.5808, 1.58313),
        (-2.75943, 0.7378, None),
        (INF, 0.832, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5138492A/numerical-example-4")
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
