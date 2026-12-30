"""Zoom lens, 11 elements, 5.853 to 17.56 mm, f/3.21 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d9, d13, d18, d20, d24
    1: (7.187, 0.618, 7.549, 2.209, 1.742, 0.504433),
    2: (4.121, 3.684, 4.484, 1.603, 5.413, 0.507515),
    3: (0.554, 7.251, 0.917, 2.516, 8.067, 0.504152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000342823, -1.01728e-05, 2.39218e-07, -9.02508e-09),
    19: (0.0, -7.06319e-05, 2.69369e-06, -2.29866e-07, 0.0),
    20: (0.0, -4.70796e-05, 2.01628e-06, -3.85764e-07, 0.0),
    21: (0.0, -0.000118709, 9.4972e-07, -4.80307e-08, 0.0),
}  # fmt: skip


def rows(d4, d9, d13, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (36.658, 0.7, 1.7725),  # 1
        (6.475, 2.422, None),
        (INF, 6.5, 1.84666),
        (INF, d4, None),
        (INF, 1.01, 1.58913),  # 5
        (-20.965, 0.1, None),
        (11.576, 1.676, 1.7859),
        (-22.204, 0.6, 1.84666),
        (-162.342, d9, None),
        (-19.565, 1.199, 1.84666),  # 10
        (-5.268, 0.6, 1.883),
        (18.45, 0.402, None),
        (INF, d13, None),
        (22.468, 2.0, 1.58913),
        (-10.66, 0.1, None),  # 15
        (12.349, 2.581, 1.497),
        (-8.786, 0.6, 1.84666),
        (-33.96, d18, None),
        (-22.681, 0.85, 1.6028),
        (11.213, d20, None),  # 20
        (8.692, 1.986, 1.6028),
        (53.704, 5.768, None),
        (INF, 1.1, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7532408B2/example-2")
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
