"""Zoom lens, 8 elements, 100 to 197.96 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (130.38, 148.61301),
    2: (84.35, 165.326867),
    3: (6.14, 221.554832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.5411e-08, 4.7198e-12, 7.4957e-17, 6.6832e-20),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (261.4, 11.42, 1.6223),  # 1
        (87.03, 35.11, None),
        (471.85, 11.42, 1.49171),
        (92.09, 22.02, None),
        (108.13, 14.48, 1.69895),  # 5
        (207.57, d6, None),
        (195.46, 14.22, 1.60311),
        (-844.45, 0.61, None),
        (88.11, 12.98, 1.51633),
        (317.68, 11.84, None),  # 10
        (95.31, 9.98, 1.51633),
        (248.95, 4.36, None),
        (-309.21, 16.58, 1.80518),
        (76.0, 4.91, None),
        (389.82, 10.7, 1.6668),  # 15
        (-106.36, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4400064A/example-3")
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
