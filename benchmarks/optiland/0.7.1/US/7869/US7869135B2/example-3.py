"""Zoom lens, 9 elements, 18.6 to 53.18 mm, f/3.65 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d15, d16, d20
    1: (34.55, 0.0, 1.8, 34.676282),
    2: (12.64, 6.5, 5.67, 34.679728),
    3: (1.39, 16.04, 11.35, 34.700077),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -7.12756e-06, -8.14594e-08, 8.25107e-10, -1.72829e-12),
    4: (0.0, -3.08638e-05, -1.98356e-07, 1.37381e-09, -5.19629e-12),
}  # fmt: skip


def rows(d6, d15, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (30.689, 1.5, 1.712995),  # 1
        (14.816, 7.04, None),
        (65.774, 2.0, 1.6),
        (16.529, 3.19, None),
        (20.857, 3.3, 1.84666),  # 5
        (34.676, d6, None),
        (38.803, 2.3, 1.517417),
        (-76.071, 0.8, None),
        (INF, 0.69, None),
        (17.832, 3.0, 1.571351),  # 10
        (-235.971, 0.42, None),
        (-43.579, 6.95, 1.717362),
        (16.69, 0.76, None),
        (31.649, 2.6, 1.568832),
        (-22.518, d15, None),  # 15
        (INF, d16, None),
        (-27.137, 1.0, 1.603112),
        (38.796, 0.5, None),
        (168.825, 3.3, 1.622992),
        (-22.295, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7869135B2/example-3")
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
