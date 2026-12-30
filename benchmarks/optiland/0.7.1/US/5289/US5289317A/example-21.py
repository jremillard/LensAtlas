"""Zoom lens, 8 elements, 28.8 to 68 mm, f/3.6 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (9.2, 8.74, 10.87747),
    2: (3.04, 3.78, 29.62767),
    3: (1.0, 2.5, 40.64265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -1.57e-05, -9.48e-08, 4.49e-11, -1.76e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-31.09, 1.3, 1.7725),  # 1
        (18.55, 1.08, None),
        (20.14, 4.37, 1.68893),
        (-1228.32, d4, None),
        (27.39, 3.83, 1.51633),  # 5
        (-33.6, 0.15, None),
        (13.62, 3.16, 1.53996),
        (224.04, 0.55, None),
        (-48.09, 3.25, 1.84666),
        (14.75, 0.42, None),  # 10
        (22.94, 2.55, 1.66693),
        (-33.04, 1.0, None),
        (INF, d13, None),
        (99.1, 4.16, 1.585),
        (-21.16, 2.92, None),  # 15
        (-12.25, 1.3, 1.7725),
        (109.04, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-21")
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
