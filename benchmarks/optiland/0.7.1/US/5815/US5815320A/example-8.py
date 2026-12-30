"""Zoom lens, 9 elements, 39.5 to 106 mm, f/3.9 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d14, d18
    1: (1.0, 3.77, 17.6, 8.423967),
    2: (10.4, 3.22, 5.56, 38.10589),
    3: (12.07, 4.62, 0.88, 63.87735),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8
    14: (0.0, -3.20541e-05, 3.07948e-05, 2.30241e-07, -2.37021e-09),
}  # fmt: skip


def rows(d4, d7, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-40.812, 1.2, 1.80518),  # 1
        (-134.12, 0.15, None),
        (38.199, 2.3, 1.713),
        (-67.729, d4, None),
        (-26.178, 1.2, 1.60311),  # 5
        (-24.169, 0.7, None),
        (INF, d7, None),
        (-16.303, 0.8, 1.60311),
        (27.958, 0.93, None),
        (19.562, 2.5, 1.84666),  # 10
        (207.838, 1.71, None),
        (27.87, 1.0, 1.84666),
        (10.519, 5.17, 1.58313),
        (-19.977, d14, None),
        (-19.484, 2.6, 1.84666),  # 15
        (-15.781, 1.54, None),
        (-16.814, 1.3, 1.713),
        (920.971, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815320A/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
