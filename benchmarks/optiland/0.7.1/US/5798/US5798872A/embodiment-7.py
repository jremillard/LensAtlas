"""Zoom lens, 8 elements, 4.8 to 14.4 mm, f/2.8 to 4.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16
    1: (1.53667, 12.68226, 8.40777, 1.0),
    2: (8.81405, 5.40488, 5.86593, 3.54184),
    3: (12.21681, 2.00212, 1.5, 7.90777),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.00011669, 4.3658e-06, -1.5811e-07),
    11: (0.0, -0.00035478, -6.411e-07, -1.2009e-07),
}  # fmt: skip


def rows(d2, d7, d10, d16):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (52.9375, 2.8, 1.60311),  # 1
        (-185.1334, d2, None),
        (30.6812, 1.0, 1.7725),
        (6.8533, 4.3009, None),
        (-16.1611, 1.0, 1.48749),  # 5
        (13.6857, 2.4, 1.80518),
        (57.5052, d7, None),
        (INF, 1.0, None),
        (-51.9348, 1.5, 1.51633),
        (-26.5762, d10, None),  # 10
        (6.871, 3.7666, 1.6779),
        (452.4983, 0.1545, None),
        (23.8871, 1.0, 1.84666),
        (6.4093, 0.9156, None),
        (24.5394, 2.2, 1.71999),  # 15
        (-15.2331, d16, None),
        (INF, 4.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.1, 1.51633),
        (INF, 4.22, 1.617),  # 20
        (INF, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 1.1967, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798872A/embodiment-7")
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
