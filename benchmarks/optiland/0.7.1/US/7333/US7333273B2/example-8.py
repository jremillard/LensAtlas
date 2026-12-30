"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d22
    1: (34.105, 1.04, 12.211, 38.5),
    2: (9.173, 6.236, 7.009, 52.275),
    3: (1.1, 11.08, 2.173, 66.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.05417e-05, 1.23041e-08, -9.58113e-12, 3.55941e-14),
    18: (0.0, 3.75962e-05, 1.51983e-07, -4.00722e-10, 3.69316e-13),
}  # fmt: skip


def rows(d7, d12, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (65.329, 1.0, 1.58913),  # 1
        (19.6848, 0.1, 1.55389),
        (17.4453, 8.8628, None),
        (-74.525, 1.0, 1.51633),
        (29.1392, 4.056, None),  # 5
        (41.846, 2.7483, 1.80518),
        (140.031, d7, None),
        (42.0101, 2.7332, 1.48749),
        (-42.2685, 4.7621, None),
        (24.2832, 3.5, 1.51633),  # 10
        (-46.842, 1.0, 1.84666),
        (462.4247, d12, None),
        (INF, 1.8772, None),
        (-40.19, 2.0, 1.84666),
        (-21.1336, 1.0, 1.7725),  # 15
        (70.4504, d16, None),
        (-40.0, 0.9463, 1.58518),
        (-35.1163, 0.1, None),
        (76.8171, 4.0986, 1.58913),
        (-18.7592, 0.1, None),  # 20
        (-54.0847, 1.0, 1.84666),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7333273B2/example-8")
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
