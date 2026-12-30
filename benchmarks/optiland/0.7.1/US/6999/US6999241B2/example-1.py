"""Zoom lens, 13 elements, 4.658 to 55.3 mm, f/2.84 to 2.832. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d12, d18, d22, d24
    1: (0.7, 27.5, 7.5, 2.0, 2.614547),
    2: (20.736, 7.464, 4.155, 5.345, 2.614233),
    3: (26.5, 1.7, 7.44, 2.06, 2.614768),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.000123365, -1.24521e-06, 3.0633e-08, -1.68776e-09),
    14: (-0.345053, -0.000255575, 2.2932e-06, -6.14819e-07, 4.25557e-09),
    15: (-2.50386, -8.71189e-05, 5.71117e-07, -4.7271e-07, 0.0),
    22: (-183.155, -0.00021634, 1.48111e-05, -3.17582e-07, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (52.574, 1.3, 1.84666),  # 1
        (29.062, 6.0, 1.48749),
        (-428.263, 0.15, None),
        (28.204, 3.8, 1.7725),
        (93.817, d5, None),  # 5
        (93.817, 0.7, 1.8061),
        (6.295, 3.55, None),
        (-20.692, 0.7, 1.6968),
        (100.0, 0.2, None),
        (27.934, 2.5, 1.84666),  # 10
        (-13.282, 1.0, 1.66547),
        (79.253, d12, None),
        (INF, 1.65, None),
        (9.655, 2.5, 1.60602),
        (-19.001, 2.35, None),  # 15
        (19.879, 1.3, 1.48749),
        (-700.0, 0.7, 1.84666),
        (8.208, d18, None),
        (11.189, 1.7, 1.6968),
        (700.0, 1.0, 1.80518),  # 20
        (36.974, 1.8, 1.60602),
        (-38.063, d22, None),
        (INF, 2.7, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6999241B2/example-1")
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
