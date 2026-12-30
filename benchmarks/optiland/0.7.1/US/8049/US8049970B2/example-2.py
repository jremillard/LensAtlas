"""Zoom lens, 8 elements, 6.61 to 31.74 mm, f/3.6 to 6.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d13, d15
    1: (1.26, 12.51, 4.42, 2.69),
    2: (7.82, 5.36, 6.52, 4.42),
    3: (13.73, 1.54, 14.1, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.089, 0.000804207, -2.03534e-05, 2.82387e-07, -1.69194e-09),
    5: (-0.329, 0.000428184, 2.10097e-05, -1.65174e-06, 1.28854e-08),
    9: (-0.166, -0.000203573, 4.18417e-05, 3.69979e-06, 0.0),
    10: (0.0, 0.000935195, 6.75272e-05, 5.3041e-06, 3.12395e-08),
    14: (-1.49, 5.63156e-05, 1.24846e-05, -1.047e-06, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (22.824, 0.8, 1.84666),  # 1
        (14.601, 2.82, 1.72916),
        (414.79, d3, None),
        (-19.623, 0.9, 1.80495),
        (5.406, 1.71, None),  # 5
        (8.975, 2.07, 1.92286),
        (20.246, d7, None),
        (INF, 0.1, None),
        (5.364, 2.57, 1.58313),
        (-16.396, 0.1, None),  # 10
        (8.877, 2.16, 1.72916),
        (-5.099, 0.4, 1.801),
        (4.24, d13, None),
        (11.188, 2.14, 1.52542),
        (-171.452, d15, None),  # 15
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8049970B2/example-2")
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
