"""Zoom lens, 11 elements, 1 to 14.86 mm, f/1.85 to 2.85. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d17, d24
    1: (0.17, 5.56, 1.88, 0.9415592),
    2: (3.74, 0.86, 1.12, 2.815833),
    3: (5.27, 0.25, 2.12, 0.8893833),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.6e-09, -0.00268595, -0.000270202, -5.30276e-05, 4.3316e-05),
}  # fmt: skip


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (15.441, 0.26, 1.84666),  # 1
        (6.435, 0.39, None),
        (10.648, 0.87, 1.6968),
        (-108.963, 0.04, None),
        (5.386, 1.08, 1.6968),  # 5
        (152.69, d6, None),
        (8.129, 0.17, 1.7725),
        (1.737, 0.75, None),
        (-3.124, 0.15, 1.6968),
        (1.98, 0.2, None),  # 10
        (2.42, 0.52, 1.84666),
        (10.697, d12, None),
        (INF, 0.33, None),
        (4.989, 0.76, 1.58313),
        (-3.222, 0.05, None),  # 15
        (-2.779, 0.22, 1.60342),
        (-5.58, d17, None),
        (3.673, 0.17, 1.84666),
        (1.91, 0.74, 1.51823),
        (-6.098, 0.22, None),  # 20
        (26.442, 0.41, 1.51823),
        (-10.127, 1.08, None),
        (INF, 1.08, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-9")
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
