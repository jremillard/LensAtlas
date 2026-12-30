"""Zoom lens, 14 elements, 1 to 19.87 mm, f/1.65 to 3.69. Optiland 0.7.1.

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
    1: (0.22, 6.68, 0.53, 2.54, 1.021127),
    2: (5.2, 1.7, 2.34, 0.73, 1.022989),
    3: (6.61, 0.29, 0.38, 2.69, 1.016321),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (-0.471958, -6.66698e-05, 0.000153449, 7.2436e-05, -5.52728e-05),
}  # fmt: skip


def rows(d6, d12, d18, d21, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (14.16, 0.29, 1.846659),  # 1
        (7.259, 0.17, None),
        (10.317, 0.71, 1.603112),
        (-67.467, 0.05, None),
        (5.595, 0.91, 1.603112),  # 5
        (59.378, d6, None),
        (12.01, 0.15, 1.882997),
        (1.485, 0.53, None),
        (-2.113, 0.15, 1.804),
        (6.321, 0.21, None),  # 10
        (5.644, 0.44, 1.846659),
        (-5.644, d12, None),
        (INF, 0.32, None),
        (24.83, 0.64, 1.719995),
        (-5.022, 0.05, None),  # 15
        (6.669, 1.18, 1.719995),
        (-2.456, 0.17, 1.846659),
        (-9.449, d18, None),
        (-3.27, 0.49, 1.846659),
        (-2.059, 0.17, 1.603112),  # 20
        (5.687, d21, None),
        (9.12, 0.74, 1.583126),
        (-3.899, 0.05, None),
        (2.953, 0.15, 1.846659),
        (1.507, 0.02, None),  # 25
        (1.544, 0.98, 1.518229),
        (26.939, 0.49, None),
        (INF, 1.07, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094312A/lens-table-13")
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
