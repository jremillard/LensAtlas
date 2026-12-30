"""Zoom lens, 11 elements, 6.28 to 62.82 mm, f/1.85 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21, d23
    1: (0.7, 19.18, 3.87, 6.13, 1.000309),
    2: (12.16, 7.72, 1.65, 8.34, 1.00685),
    3: (19.18, 0.7, 8.94, 1.05, 0.995232),
}

ASPHERES = {  # surface: K, A4, A6
    12: (-0.352744, -7.91814e-05, -1.0212e-06),
    16: (-0.438557, 0.000254699, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (36.104, 1.2, 1.84666),  # 1
        (21.717, 4.8, 1.51633),
        (-446.101, 0.2, None),
        (20.034, 3.1, 1.603112),
        (69.438, d5, None),  # 5
        (55.981, 0.7, 1.882997),
        (6.599, 2.59, None),
        (-24.148, 0.6, 1.48749),
        (12.501, 0.87, None),
        (11.342, 1.35, 1.92286),  # 10
        (26.476, d11, None),
        (8.969, 2.79, 1.6935),
        (-54.137, 1.3, None),
        (INF, 2.07, None),
        (59.56, 0.6, 1.84666),  # 15
        (6.958, 0.37, None),
        (10.684, 2.44, 1.48749),
        (228.828, d18, None),
        (12.58, 2.39, 1.834807),
        (-15.412, 0.6, 1.761821),  # 20
        (-1232.856, d21, None),
        (INF, 2.21, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7199942B2/example-3")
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
