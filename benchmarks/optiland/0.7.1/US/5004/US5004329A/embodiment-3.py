"""Zoom lens, 11 elements, 36.2 to 101.3 mm, f/4.65 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (1.6, 11.243, 6.886945),
    2: (9.263, 5.138, 22.685633),
    3: (13.351, 0.8, 49.870513),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-1.6526, -3.3961e-05, -9.5783e-08),
    19: (0.0917, 2.7982e-05, 1.5301e-07),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (29.4871, 1.0, 1.85026),  # 1
        (16.7607, 3.0, 1.6516),
        (24.5303, 0.15, None),
        (16.4144, 3.0, 1.60311),
        (46.839, d5, None),  # 5
        (-16.6003, 0.8, 1.7725),
        (33.9165, 0.9389, None),
        (41.7858, 2.0, 1.84666),
        (-26.1098, 1.0, None),
        (INF, 1.0, None),  # 10
        (33.6148, 2.2, 1.60311),
        (-28.8448, 0.5231, None),
        (-17.6954, 0.8, 1.78472),
        (30.9694, 2.8, 1.60311),
        (-12.171, d15, None),  # 15
        (-67.6147, 4.2, 1.80518),
        (-17.2596, 1.0, 1.7725),
        (139.7842, 4.4, None),
        (-16.1831, 1.2, 1.7725),
        (-40.4614, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5004329A/embodiment-3")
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
