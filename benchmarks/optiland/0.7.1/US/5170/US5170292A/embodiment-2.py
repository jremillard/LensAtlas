"""Zoom lens, 12 elements, 24 to 45 mm, f/4.18 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d21, d25
    1: (4.52, 6.39, 14.0, 6.633067),
    2: (12.0, 5.84, 7.36, 19.346903),
    3: (21.54, 3.58, 2.01, 37.501827),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.4692e-08, 8.283e-10, -1.0559e-11, 8.1596e-15),
    24: (0.0, 6.5257e-06, 2.5092e-09, 6.6515e-12, -2.0944e-13),
}  # fmt: skip


def rows(d4, d11, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (121.798, 1.6, 1.834),  # 1
        (26.137, 14.5, None),
        (41.949, 7.68, 1.603),
        (-57.027, d4, None),
        (-48.488, 1.4, 1.83481),  # 5
        (20.671, 0.85, None),
        (27.493, 3.85, 1.80518),
        (-68.388, 6.167, None),
        (29.294, 2.15, 1.6968),
        (62.017, 1.1, None),  # 10
        (INF, d11, None),
        (-254.813, 1.25, 1.834),
        (27.513, 0.2, None),
        (30.527, 4.85, 1.51728),
        (-22.511, 0.2, None),  # 15
        (96.238, 3.25, 1.804),
        (-30.954, 1.38, None),
        (-19.483, 1.25, 1.7847),
        (286.545, 0.35, None),
        (210.745, 4.0, 1.618),  # 20
        (-22.361, d21, None),
        (-36.926, 3.55, 1.84666),
        (-20.731, 2.729, None),
        (-17.605, 1.55, 1.788),
        (112.513, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5170292A/embodiment-2")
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
