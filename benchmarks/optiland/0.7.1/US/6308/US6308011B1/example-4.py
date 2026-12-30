"""Zoom lens, 7 elements, 5.3 to 15.48 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (16.6, 2.92, 4.057225),
    2: (4.37, 12.49, 4.065263),
    3: (2.21, 17.42, 4.074549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.298105, -0.000153388, -6.35996e-07, -8.48145e-08, -6.59415e-10),
    13: (-56.7479, 0.000512602, 1.80615e-07, 2.84359e-06, -1.39202e-07),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (16.265, 1.4, 1.6935),  # 1
        (7.191, 1.5, None),
        (18.988, 0.8, 1.83481),
        (6.398, 1.52, None),
        (8.26, 2.2, 1.84666),  # 5
        (16.484, d6, None),
        (INF, 1.5, None),
        (6.755, 3.63, 1.834),
        (-35.118, 0.14, None),
        (-15.971, 1.9, 1.84666),  # 10
        (6.476, 1.13, None),
        (8.623, 2.0, 1.6935),
        (-40.991, d13, None),
        (11.763, 1.4, 1.51823),
        (79.007, 0.65, None),  # 15
        (INF, 3.44, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6308011B1/example-4")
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
