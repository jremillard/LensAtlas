"""Zoom lens, 10 elements, 6.25 to 17.94 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.31  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20, d26
    1: (0.5, 9.11, 5.68, 5.31, 1.310148),
    2: (4.97, 4.64, 3.23, 7.75, 1.316545),
    3: (8.61, 1.0, 2.48, 8.5, 1.322437),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 5.679e-05, -3.6862e-07, 6.2781e-09),
    19: (0.0, 0.00042158, 6.4306e-05, -4.263e-06),
    20: (0.0, 0.0021373, 0.00012709, -5.4797e-06),
    21: (0.0, -8.469e-05, 8.931e-06, -6.5207e-07),
    22: (0.0, 2.7739e-06, -2.5641e-06, -8.241e-07),
}  # fmt: skip


def rows(d7, d12, d15, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (33.6, 0.6, 1.84666),  # 1
        (9.785, 1.92, None),
        (INF, 4.94, 1.84666),
        (INF, 4.94, 1.84666),
        (INF, 0.2, None),  # 5
        (17.899, 2.15, 1.7432),
        (-18.217, d7, None),
        (26.085, 0.5, 1.7725),
        (8.399, 1.07, None),
        (-8.94, 0.5, 1.6968),  # 10
        (12.82, 1.0, 1.84666),
        (-126.011, d12, None),
        (INF, 0.852, None),
        (19.551, 1.04, 1.8061),
        (-179.069, d15, None),  # 15
        (8.124, 4.0, 1.72916),
        (-30.317, 2.64, 1.92286),
        (10.154, 0.89, None),
        (5.802, 1.2, 1.5247),
        (8.546, d20, None),  # 20
        (11.212, 2.17, 1.5247),
        (40.698, 0.93, None),
        (INF, 0.85, 1.51633),
        (INF, 0.2, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7242529B2/embodiment-2")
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
