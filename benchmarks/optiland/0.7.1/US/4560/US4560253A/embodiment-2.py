"""Zoom lens, 7 elements, 68.2 to 36 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13
    1: (0.8, 59.462564),
    2: (17.2, 49.429016),
    3: (41.1, 41.709303),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -3.2454086e-06, -1.6458645e-09, -1.2334671e-11),
}  # fmt: skip


def rows(d5, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (197.705, 2.0, 1.744),  # 1
        (23.754, 5.7, None),
        (32.8, 4.3, 1.71736),
        (86.956, 0.15, 1.52),
        (70.502, d5, None),  # 5
        (35.91, 3.0, 1.67),
        (-210.68, 0.15, None),
        (23.426, 2.8, 1.67),
        (88.401, 4.191, None),
        (-109.921, 4.067, 1.75),  # 10
        (18.693, 4.6, None),
        (892.777, 2.8, 1.6727),
        (-33.382, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4560253A/embodiment-2")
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
