"""Zoom lens, 13 elements, 28.97 to 82.138 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d21, d26
    1: (41.2, 0.402, 36.30974),
    2: (11.328, 6.76, 48.99287),
    3: (0.7, 12.869, 61.16993),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.095e-06, -1.8006e-09, 1.7859e-11, -1.417e-14),
}  # fmt: skip


def rows(d10, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (51.037, 2.2, 1.804),  # 1
        (23.922, 6.29, None),
        (80.529, 3.0, 1.49171),
        (80.529, 0.96, None),
        (163.489, 1.7, 1.804),  # 5
        (33.28, 4.71, None),
        (58.956, 2.39, 1.69895),
        (105.309, 0.15, None),
        (33.532, 2.86, 1.76182),
        (51.323, d10, None),  # 10
        (35.727, 3.88, 1.6968),
        (556.159, 0.13, None),
        (40.076, 2.06, 1.691),
        (58.376, 0.13, None),
        (21.262, 3.86, 1.691),  # 15
        (57.894, 2.87, None),
        (INF, 1.0, None),
        (426.769, 3.05, 1.84666),
        (15.272, 2.16, None),
        (38.365, 3.62, 1.5927),  # 20
        (-43.22, d21, None),
        (-119.827, 3.89, 1.69895),
        (-35.698, 0.83, 1.804),
        (70.246, 0.41, None),
        (60.762, 2.1, 1.50137),  # 25
        (-81.185, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4571031A/example-2")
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
