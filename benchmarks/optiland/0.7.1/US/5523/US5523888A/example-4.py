"""Zoom lens, 14 elements, 28.84 to 101.5 mm, f/3.5 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19, d25
    1: (7.08, 2.6, 10.1, 4.884194),
    2: (4.54, 12.19, 4.32, 21.21914),
    3: (1.45, 21.64, 0.82, 46.80183),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.2757, 1.867e-05, -1.44e-08, -3.877e-10),
}  # fmt: skip


def rows(d5, d10, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-88.02, 1.3, 1.7725),  # 1
        (46.12, 1.04, None),
        (45.13, 2.9, 1.80518),
        (-149.73, 1.2, 1.65844),
        (38.02, d5, None),  # 5
        (37.38, 1.0, 1.84666),
        (18.65, 2.9, 1.48749),
        (157.55, 0.3, None),
        (27.35, 3.1, 1.60311),
        (-51.26, d10, None),  # 10
        (-17.43, 0.87, 1.64769),
        (-64.45, 1.1, None),
        (INF, 1.0, None),
        (-291.09, 0.8, 1.48749),
        (37.16, 2.68, 1.84666),  # 15
        (-43.91, 4.45, None),
        (38.1, 1.1, 1.84666),
        (12.77, 5.6, 1.58313),
        (-23.29, d19, None),
        (-54.35, 4.0, 1.84666),  # 20
        (-18.59, 0.2, None),
        (-21.49, 1.3, 1.8061),
        (82.65, 5.75, None),
        (-16.5, 1.5, 1.7859),
        (-44.14, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5523888A/example-4")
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
