"""Zoom lens, 11 elements, 8.8905 to 48.9 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d21, d23
    1: (0.54, 16.0, 5.27, 3.14, 10.43, 0.1569402),
    2: (15.42, 1.86, 4.53, 2.89, 10.68, 0.1662621),
    3: (18.23, 2.58, 1.0, 2.53, 11.04, 0.1782234),
    4: (0.54, 16.0, 5.27, 3.12, 10.45, 0.1589714),
    5: (15.42, 1.86, 4.53, 2.62, 10.95, 0.174127),
    6: (18.23, 2.58, 1.0, 1.92, 11.65, 0.2067986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.9727, -9.4071e-05, 1.31e-07, 2.417e-09, -3.8505e-11),
    21: (-1.2444, 2.8463e-05, 1.8552e-06, -4.1188e-08, -5.9132e-10),
}  # fmt: skip


def rows(d5, d10, d12, d15, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (56.53, 0.9, 1.8467),  # 1
        (30.55, 5.58, 1.5891),
        (-98.83, 0.2, None),
        (24.64, 3.18, 1.5891),
        (56.13, d5, None),  # 5
        (23.28, 0.85, 1.7432),
        (10.01, 3.37, None),
        (-15.46, 0.85, 1.7432),
        (11.61, 2.57, 1.8467),
        (330.0, d10, None),  # 10
        (-16.65, 0.85, 1.7352),
        (-78.4, d12, None),
        (14.87, 3.8, 1.5891),
        (-31.54, 0.8, None),
        (INF, d15, None),  # 15
        (14.18, 4.05, 1.713),
        (-112.2, 0.2, None),
        (52.07, 0.85, 1.8052),
        (8.527, 1.08, None),
        (13.85, 2.55, 1.5891),  # 20
        (-44.88, d21, None),
        (INF, 5.78, 1.5231),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5048939A/example-7")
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
