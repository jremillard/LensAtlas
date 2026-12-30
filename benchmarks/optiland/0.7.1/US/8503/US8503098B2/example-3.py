"""Projection zoom lens, 9 elements, 0.9956 to 1.0956 mm, f/1.7 to 1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d15, d20
    1: (1.3547, 0.3503, 0.0386, 0.01142616),
    2: (1.2114, 0.3674, 0.1648, 0.01121706),
    3: (1.076, 0.3939, 0.2736, 0.01109185),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.1084027, 0.1752057, 0.00219128, -0.06653746, -0.02992334, 0.02807925, 0.01765431, -0.009175447),
    2: (0.0, 0.118727, 0.1443946, 0.05533425, -0.02189696, -0.02685417, -0.02639156, -0.007914161, 0.03943842),
}  # fmt: skip


def rows(d4, d8, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-3.526, 0.2326, 1.491),  # 1
        (971.077, 0.2842, None),
        (12.147, 0.093, 1.51633),
        (1.424, d4, None),
        (6.517, 0.1696, 1.80518),  # 5
        (424.158, 1.4985, None),
        (1.521, 0.2891, 1.65844),
        (-19.429, d8, None),
        (1.498, 0.0776, 1.51823),
        (0.92, 0.6018, None),  # 10
        (-0.841, 0.1008, 1.78472),
        (3.847, 0.3915, 1.497),
        (-1.134, 0.0155, None),
        (7.26, 0.3027, 1.67003),
        (-2.064, d15, None),  # 15
        (2.726, 0.2473, 1.67003),
        (-12.864, 0.597, None),
        (INF, 1.5273, 1.518249),
        (INF, 0.1473, 1.460075),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8503098B2/example-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
