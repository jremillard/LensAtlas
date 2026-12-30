"""Zoom lens, 10 elements, 36.11 to 101.58 mm, f/3.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d20
    1: (0.8, 3.2, 14.1, 6.23293),
    2: (5.94, 6.26, 6.77, 24.922701),
    3: (13.98, 5.49, 0.87, 54.134363),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 5.79115e-05, 1.52487e-07, -4.84236e-09),
}  # fmt: skip


def rows(d4, d7, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-51.746, 1.2, 1.80518),  # 1
        (-148.929, 0.15, None),
        (28.469, 2.77, 1.60311),
        (-171.588, d4, None),
        (664.184, 1.0, 1.48749),  # 5
        (29.527, 2.6, None),
        (INF, d7, None),
        (-13.837, 0.8, 1.48749),
        (-56.653, 0.73, None),
        (19.774, 2.05, 1.80518),  # 10
        (267.805, 2.11, None),
        (30.993, 0.98, 1.80518),
        (9.562, 5.56, 1.58313),
        (-22.733, d14, None),
        (-23.622, 2.8, 1.84666),  # 15
        (-17.496, 0.18, None),
        (-23.624, 1.35, 1.6968),
        (-207.051, 2.78, None),
        (-28.694, 1.55, 1.6968),
        (-1961.185, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815320A/example-16")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
