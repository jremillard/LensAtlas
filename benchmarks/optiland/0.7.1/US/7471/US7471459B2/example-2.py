"""Zoom lens, 5 elements, 6.276 to 18.198 mm, f/3.25 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (11.19, 3.56, 4.21),
    2: (4.99, 4.37, 6.63),
    3: (1.5, 4.93, 11.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.549, -0.000109327, -1.4388e-05, 1.34815e-07, -5.73863e-09),
    6: (-0.795, 0.00148463, 3.05264e-05, 1.15726e-05, -1.32653e-07),
    8: (0.0, 0.00240186, 0.000276882, -3.25134e-05, 9.56196e-06),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-68.489, 1.0, 1.8061),  # 1
        (4.409, 1.19, None),
        (8.039, 1.67, 2.00069),
        (23.572, d4, None),
        (INF, -0.5, None),  # 5
        (3.689, 3.79, 1.497),
        (-10.025, 1.0, 1.84666),
        (-28.095, d8, None),
        (-4.148, 0.8, 1.883),
        (-5.287, d10, None),  # 10
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.59, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471459B2/example-2")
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
