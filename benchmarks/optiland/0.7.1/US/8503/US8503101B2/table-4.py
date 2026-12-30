"""Zoom lens, 10 elements, 1.8 to 106.86 mm, f/2.06 to 6.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.09  # no value depends on it

POSITIONS = {  # d5, d12, d15, d18, d20
    1: (0.39, 21.83, 9.59, 6.45, 2.16846),
    2: (16.38, 5.84, 3.63, 12.42, 2.16414),
    3: (20.38, 1.84, 13.99, 2.05, 2.15342),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.216118, 0.000469607, 4.90912e-05, 1.7315e-07, 2.61798e-08),
    15: (6.98905, 0.00087832, 4.01259e-05, 2.6551e-06, -3.49292e-08),
    16: (0.505978, -0.000242671, -1.55001e-07, 1.08712e-07, -3.39122e-09),
}  # fmt: skip


def rows(d5, d12, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (44.181, 1.0, 2.0033),  # 1
        (17.248, 4.44, 1.497),
        (-132.579, 0.15, None),
        (19.107, 3.4, 1.83481),
        (243.367, d5, None),  # 5
        (36.854, 0.5, 2.0033),
        (3.577, 1.96, None),
        (-10.894, 0.5, 2.0033),
        (45.665, 0.1, None),
        (8.141, 1.8, 1.94595),  # 10
        (-10.321, 0.5, 1.883),
        (18.318, d12, None),
        (INF, 0.15, None),
        (9.562, 1.36, 1.58313),
        (43.182, d15, None),  # 15
        (16.444, 2.44, 1.58313),
        (-5.903, 0.5, 1.94595),
        (-8.738, d18, None),
        (INF, 1.89, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8503101B2/table-4")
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
