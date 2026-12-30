"""Zoom lens, 8 elements, 36 to 68 mm, f/3.5 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d16, d19
    1: (17.019, 4.0, 21.00044),
    2: (7.198, 10.603, 21.01563),
    3: (0.514, 19.092, 21.04214),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.5354e-06, 3.2245e-09, 4.4173e-12),
    2: (0.0, -2.3212e-06, -1.9659e-09, 8.2312e-12),
}  # fmt: skip


def rows(d4, d16, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-180.93, 1.37, 1.7725),  # 1
        (20.08, 3.11, None),
        (24.24, 3.5, 1.80518),
        (44.2, d4, None),
        (26.95, 5.0, 1.6968),  # 5
        (-114.77, 0.2, None),
        (15.24, 5.27, 1.6516),
        (37.13, 1.12, None),
        (-630.57, 2.3, 1.84666),
        (12.71, 1.02, None),  # 10
        (26.49, 4.0, 1.6727),
        (-45.53, 0.5, None),
        (INF, 1.0, None),
        (INF, 7.0, 1.51633),
        (INF, 1.0, None),  # 15
        (INF, d16, None),
        (-19.5, 1.2, 1.7725),
        (54.26, 6.0, 1.59551),
        (-19.93, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707103A/example")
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
