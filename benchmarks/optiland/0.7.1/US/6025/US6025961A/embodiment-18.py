"""Zoom lens, 4 elements, 3.3 to 9.9 mm, f/2.64 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (16.652, 1.5, 3.309082),
    2: (6.592, 3.399, 3.308186),
    3: (0.8, 6.679, 3.306209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0011057, -1.5152e-05, 0.0, 0.0),
    3: (0.0, -0.0017483, -1.4633e-05, -2.9685e-06, 2.1243e-07),
    4: (0.0, -0.0018154, -3.0003e-05, 0.0, 0.0),
    6: (0.0, -0.0007464, -6.265e-05, 1.2105e-05, -1.4787e-06),
    8: (0.0, 0.0034758, 7.464e-05, 7.1143e-05, -2.3207e-07),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-31.042, 1.5, 1.4914),  # 1
        (4.012, 3.0, None),
        (23.226, 1.14, 1.84666),
        (104.309, d4, None),
        (INF, 0.2, None),  # 5
        (3.487, 4.52, 1.4914),
        (-4.254, 1.0, 1.80518),
        (-14.493, d8, None),
        (INF, 2.85, 1.54426),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-18")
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
