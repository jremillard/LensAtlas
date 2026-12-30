"""Zoom lens, 10 elements, 6.454 to 19.361 mm, f/2.8 to 5.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d15, d18, d22
    1: (11.069, 0.718, 3.285, 1.296469),
    2: (6.035, 1.113, 7.923, 1.253523),
    3: (0.841, 5.107, 9.123, 1.231892),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000130553, -8.92741e-07, 1.90687e-08, -1.71335e-09),
    14: (0.0, -0.00103887, -8.27444e-05, -3.59425e-06, 0.0),
    15: (0.0, 0.000961382, -0.000100606, 0.0, 0.0),
    19: (0.0, 0.0010868, -6.85269e-06, 2.96434e-08, 0.0),
    20: (0.0, 0.00262317, -5.1711e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (26.305, 0.8, 1.76802),  # 1
        (9.113, 1.67, None),
        (INF, 7.85, 1.84666),
        (INF, 0.97, None),
        (-6.963, 0.6, 1.48749),  # 5
        (46.119, 1.28, 1.84666),
        (-30.828, d7, None),
        (INF, 0.1, None),
        (7.585, 2.43, 1.48749),
        (-61.936, 0.0, None),  # 10
        (7.627, 2.41, 1.7433),
        (-76.996, 0.7, 1.84666),
        (7.372, 1.096, None),
        (6.914, 1.96, 1.53048),
        (14.642, d15, None),  # 15
        (55.976, 0.7, 1.8042),
        (4.654, 1.7, 1.71736),
        (10.125, d18, None),
        (12.822, 2.56, 1.53048),
        (-19.37, 0.81, None),  # 20
        (INF, 1.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7458735B2/example-1")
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
