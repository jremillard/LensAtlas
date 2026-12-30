"""Zoom lens, 12 elements, 6.57 to 64.6 mm, f/3.6 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d18, d20, d23, d25
    1: (0.7, 20.08, 1.5, 6.07, 6.42, 1.513824),
    2: (14.46, 3.81, 4.0, 2.63, 9.87, 1.513687),
    3: (19.3, 1.48, 1.5, 9.28, 3.21, 1.517055),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-153.867, -0.000173137, 1.468e-05, -3.82811e-07),
    20: (-0.200596, 7.52282e-07, -6.45104e-07, 1.81296e-08),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (33.377, 1.3, 1.805181),  # 1
        (21.174, 4.0, 1.496999),
        (-240.1, 0.1, None),
        (19.793, 2.4, 1.603112),
        (53.667, d5, None),  # 5
        (44.81, 0.7, 1.882997),
        (5.91, 2.91, None),
        (-31.654, 0.6, 1.696797),
        (18.575, 0.4, None),
        (10.881, 1.7, 1.92286),  # 10
        (28.343, d11, None),
        (INF, 1.5, None),
        (10.638, 2.0, 1.6935),
        (-38.183, 3.46, None),
        (57.052, 0.6, 1.84666),  # 15
        (8.362, 0.17, None),
        (11.582, 2.1, 1.603112),
        (-22.242, d18, None),
        (-38.536, 0.5, 1.51633),
        (14.169, d20, None),  # 20
        (14.777, 2.9, 1.804),
        (-17.837, 0.6, 1.84666),
        (-69.384, d23, None),
        (INF, 1.0, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7894135B2/example-2")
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
