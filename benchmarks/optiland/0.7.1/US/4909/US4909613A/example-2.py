"""Zoom lens, 10 elements, 36 to 131 mm, f/3.57 to 10.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19
    1: (11.289, 1.384392),
    2: (4.907, 22.221416),
    3: (1.116, 57.286528),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.59205e-06, 1.7935e-08, -1.96709e-10),
    12: (0.0, 4.69171e-07, 1.15662e-07, -1.63555e-09),
}  # fmt: skip


def rows(d12, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (28.061, 2.6, 1.80518),  # 1
        (64.571, 2.42, None),
        (-23.719, 3.82, 1.7725),
        (830.573, 2.91, None),
        (23.243, 2.1, 1.61765),  # 5
        (-31.649, 0.3, None),
        (-22.672, 0.8, 1.8503),
        (29.697, 0.3, None),
        (71.601, 2.1, 1.58913),
        (-18.11, 0.2, None),  # 10
        (35.223, 2.1, 1.58913),
        (-41.908, d12, None),
        (-82.219, 3.4, 1.5927),
        (-21.081, 2.4, None),
        (-23.454, 1.1, 1.7725),  # 15
        (130.621, 5.4, None),
        (-14.113, 1.5, 1.7725),
        (343.982, 5.1, 1.80518),
        (-37.839, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4909613A/example-2")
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
