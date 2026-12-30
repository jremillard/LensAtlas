"""Compact zoom lens for 35 mm film, f = 29 to 38.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d8, d10
    1: (5.906, 0.137, 16.8, 6.0),
    2: (4.562, 7.453, 6.262, 16.538),
    3: (5.267, 2.985, 12.412, 10.389),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -9.612e-05, -1.974e-06, 3.889e-08, -7.506e-10),
}  # fmt: skip


def rows(d2, d7, d8, d10):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-18.012, 1.0, 1.80831),  # 1
        (474.104, d2, None),
        (58.005, 2.7, 1.57829),
        (-19.016, 0.2, None),
        (13.636, 3.0, 1.48914),  # 5
        (-20.931, 2.5, 1.81265),
        (-104.385, d7, None),
        (INF, d8, None),
        (-10.036, 1.2, 1.49354),
        (-23.395, d10, None),  # 10
        (INF, 4.999, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268792A/embodiment-10")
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
