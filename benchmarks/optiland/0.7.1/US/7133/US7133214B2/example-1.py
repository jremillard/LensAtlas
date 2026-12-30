"""Zoom lens, 12 elements, 4.86 to 46.73 mm, f/1.85 to 2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d25
    1: (0.6, 15.77, 4.21, 4.65, 2.125793),
    2: (8.16, 8.21, 1.9, 6.95, 2.134901),
    3: (15.72, 0.65, 5.54, 3.31, 2.138602),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.18605, -0.00011849, -6.4358e-07, 6.5716e-11, -1.3436e-12),
}  # fmt: skip


def rows(d5, d13, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (45.439, 1.05, 1.84666),  # 1
        (21.972, 4.42, 1.60311),
        (-175.91, 0.17, None),
        (18.527, 2.68, 1.7725),
        (49.994, d5, None),  # 5
        (40.31, 0.6, 1.84666),
        (6.119, 2.0, None),
        (-15.571, 0.6, 1.7725),
        (15.571, 1.7, None),
        (14.649, 2.27, 1.84666),  # 10
        (-11.573, 0.07, None),
        (-10.432, 0.6, 1.7725),
        (49.276, d13, None),
        (9.009, 2.13, 1.6935),
        (146.263, 1.25, None),  # 15
        (INF, 2.62, None),
        (17.86, 0.6, 1.84666),
        (7.66, 0.45, None),
        (14.925, 1.34, 1.60311),
        (-247.566, d20, None),  # 20
        (11.668, 2.74, 1.713),
        (-9.023, 0.5, 1.84666),
        (-46.321, d23, None),
        (INF, 2.4, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7133214B2/example-1")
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
