"""Zoom lens, 14 elements, 1 to 19.89 mm, f/1.65 to 3.69. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d18, d21, d29
    1: (0.22, 6.68, 0.52, 2.87, 1.097461),
    2: (5.2, 1.7, 2.39, 1.0, 1.088797),
    3: (6.61, 0.29, 0.52, 2.87, 1.0933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (-0.518006, 0.000288359, 0.000163206, 8.64643e-05, -4.65602e-05),
}  # fmt: skip


def rows(d6, d12, d18, d21, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (14.031, 0.29, 1.846659),  # 1
        (7.255, 0.17, None),
        (10.275, 0.71, 1.603112),
        (-73.155, 0.05, None),
        (5.592, 0.91, 1.603112),  # 5
        (56.632, d6, None),
        (12.094, 0.15, 1.882997),
        (1.481, 0.53, None),
        (-2.118, 0.15, 1.804),
        (6.456, 0.21, None),  # 10
        (5.707, 0.44, 1.846659),
        (-5.707, d12, None),
        (INF, 0.32, None),
        (25.382, 0.64, 1.719995),
        (-4.947, 0.05, None),  # 15
        (6.79, 1.18, 1.719995),
        (-2.463, 0.17, 1.846659),
        (-9.436, d18, None),
        (-3.313, 0.49, 1.846659),
        (-2.086, 0.17, 1.603112),  # 20
        (5.636, d21, None),
        (9.117, 0.74, 1.583126),
        (-3.865, 0.05, None),
        (2.938, 0.15, 1.846659),
        (1.509, 0.02, None),  # 25
        (1.542, 0.98, 1.518229),
        (24.557, 0.49, None),
        (INF, 0.91, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5847882A/example-8")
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
