"""Zoom lens, 10 elements, 38.12 to 107.19 mm, f/3.73 to 8.28. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d14, d20
    1: (1.24, 3.5, 13.81, 6.779577),
    2: (9.49, 6.22, 3.86, 35.52505),
    3: (13.06, 6.01, 1.06, 53.31812),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8
    14: (0.0, -3.20745e-05, 4.45969e-05, 2.48125e-07, -2.33496e-09),
}  # fmt: skip


def rows(d4, d7, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-34.798, 1.2, 1.80518),  # 1
        (-84.318, 0.15, None),
        (35.591, 1.9, 1.713),
        (-86.953, d4, None),
        (-37.32, 1.2, 1.60311),  # 5
        (-32.03, 0.7, None),
        (INF, d7, None),
        (-16.527, 0.8, 1.60311),
        (26.302, 0.95, None),
        (19.051, 2.5, 1.80518),  # 10
        (512.458, 1.48, None),
        (25.542, 1.0, 1.84666),
        (10.34, 5.2, 1.58313),
        (-19.055, d14, None),
        (-23.107, 2.6, 1.84666),  # 15
        (-17.072, 0.2, None),
        (-22.179, 1.3, 1.6968),
        (-175.187, 3.69, None),
        (-20.279, 1.5, 1.6968),
        (-76.626, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815320A/example-1")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
