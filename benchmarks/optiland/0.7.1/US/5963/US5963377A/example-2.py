"""Zoom lens, 7 elements, 8.1 to 15.6 mm, f/3.62 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d14, d18
    1: (6.6, 2.279, 0.2, 0.538866),
    2: (4.452, 1.292, 3.336, 0.53804),
    3: (1.924, 0.9, 6.255, 0.539907),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    8: (0.0, 0.0, 0.0044421, 0.0, 0.0014294, 0.0, -0.00010774, 0.0, -1.3632e-05, 0.0, 0.0),
    9: (0.0, 0.0, 0.0093343, 0.0, 0.0017133, 0.0, 0.00017999, 0.0, 1.0903e-05, 0.0, 0.0),
    11: (0.0, 0.0007026, 0.0011884, 0.0015588, 4.4258e-05, -7.8636e-05, 0.0001403, -6.6205e-05, 1.1538e-05, 1.0503e-07, 1.2478e-06),
    12: (0.0, 0.0, 0.0025074, 0.00022417, 0.00014899, 6.8389e-06, 2.4089e-05, -4.0559e-05, 2.1298e-05, -5.0301e-07, 1.5328e-10),
}  # fmt: skip


def rows(d4, d10, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-276.988, 0.8, 1.801),  # 1
        (8.848, 1.1, None),
        (8.297, 2.0, 1.834),
        (12.519, d4, None),
        (INF, 0.2, None),  # 5
        (2.68, 1.9, 1.48749),
        (-10.547, 0.16, None),
        (-5.032, 0.797, 1.84666),
        (-9.935, 0.398, None),
        (INF, d10, None),  # 10
        (-6.671, 0.64, 1.5834),
        (-7.249, 1.5, None),
        (-2.938, 0.3, 1.51823),
        (-7.236, d14, None),
        (INF, 1.5, 1.5168),  # 15
        (INF, 0.2, None),
        (INF, 1.9, 1.6405),
        (-7.407, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5963377A/example-2")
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
