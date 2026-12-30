"""Zoom lens, 10 elements, 1 to 5.56 mm, f/1.8 to 2.4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d21
    1: (0.1, 1.91, 1.38, 0.72726),
    2: (1.84, 0.85, 1.1, 1.009945),
    3: (2.86, 0.23, 1.42, 0.682189),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.04769, -0.02347, 0.02179),
}  # fmt: skip


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (8.927, 0.139, 1.80518),  # 1
        (3.812, 0.494, 1.60311),
        (-19.739, 0.021, None),
        (3.122, 0.322, 1.61271),
        (8.993, d5, None),  # 5
        (2.437, 0.086, 1.7495),
        (0.802, 0.36, None),
        (-1.098, 0.086, 1.53172),
        (1.25, 0.247, 1.84666),
        (113.103, d10, None),  # 10
        (INF, 0.1, None),
        (1.721, 0.301, 1.51633),
        (-5.555, d13, None),
        (80.968, 0.086, 1.84666),
        (1.913, 0.064, None),  # 15
        (2.649, 0.268, 1.60311),
        (-2.328, 0.016, None),
        (1.712, 0.258, 1.51633),
        (INF, 0.537, None),
        (INF, 0.645, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-10")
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
