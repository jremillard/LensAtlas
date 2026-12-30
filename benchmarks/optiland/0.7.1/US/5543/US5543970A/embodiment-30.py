"""Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d12, d14
    1: (33.771, 1.0, 13.0, 5.0, 14.77017),
    2: (16.411, 18.36, 10.426, 7.574, 14.77282),
    3: (2.0, 32.771, 12.48, 5.52, 14.77342),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -9.6988e-05, -3.9027e-07, -1.353e-08),
    10: (0.0, 5.3219e-06, 3.2571e-08, 1.8999e-09),
    12: (0.0, 7.2668e-05, 3.8585e-08, 6.1664e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (30.167, 1.5, 1.84666),  # 1
        (21.426, 1.4, None),
        (22.821, 5.3, 1.713),
        (181.786, d4, None),
        (-1446.55, 1.2, 1.7725),  # 5
        (8.252, 4.0, None),
        (53.913, 2.2, 1.84666),
        (-112.046, d8, None),
        (INF, d9, None),
        (13.898, 1.5, 1.84666),  # 10
        (9.227, 7.2, 1.618),
        (-42.987, d12, None),
        (INF, 5.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-30")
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
