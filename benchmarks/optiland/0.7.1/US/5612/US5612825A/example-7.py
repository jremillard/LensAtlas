"""Zoom lens, 10 elements, 1 to 9.45 mm, f/1.6 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d20
    1: (0.12, 3.18, 1.46, 0.9783071),
    2: (1.07, 2.23, 1.08, 1.358232),
    3: (3.08, 0.22, 1.46, 0.9891472),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.0685483, 0.00257805, -0.00289291, -0.085915),
    12: (-0.128282, -0.0178597, 0.000398701, -0.000187841),
}  # fmt: skip


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (8.2974, 0.1538, 1.80518),  # 1
        (3.5793, 0.7538, 1.51633),
        (-9.9405, 0.0308, None),
        (2.8066, 0.3385, 1.7432),
        (5.0462, d5, None),  # 5
        (2.3885, 0.0769, 1.883),
        (0.9753, 0.5615, None),
        (-1.2635, 0.0769, 1.60311),
        (1.4569, 0.3231, 1.84666),
        (65.626, d10, None),  # 10
        (INF, 0.22, None),
        (2.8885, 0.5077, 1.58313),
        (-5.4355, d13, None),
        (4.9507, 0.1077, 1.84666),
        (1.7484, 0.5385, 1.48749),  # 15
        (-6.2998, 0.0308, None),
        (4.3446, 0.3077, 1.48749),
        (-4.6929, 0.7692, None),
        (INF, 0.7692, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5612825A/example-7")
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
