"""Zoom projection lens, 10 elements, 28.91 to 86.87 mm, f/4.16 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d19
    1: (38.34, 1.89, 15.04, 38.340592),
    2: (14.02, 8.09, 8.84, 11.61),
    3: (0.97, 14.94, 1.99, 34.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 2.38066e-05, 1.4985e-07, -1.89543e-09, 1.00939e-11),
}  # fmt: skip


def rows(d6, d11, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (43.239, 1.8, 1.666718),  # 1
        (19.88, 9.03, None),
        (-78.719, 1.6, 1.622992),
        (55.339, 0.15, None),
        (32.137, 2.71, 1.84666),  # 5
        (57.907, d6, None),
        (39.559, 1.0, 1.84666),
        (21.679, 4.14, 1.603112),
        (-77.549, 0.1, None),
        (34.078, 2.48, 1.622992),  # 10
        (-507.551, d11, None),
        (INF, 1.72, None),
        (-85.718, 0.8, 1.666718),
        (11.985, 2.87, 1.762001),
        (49.521, d15, None),  # 15
        (-110.546, 1.0, 1.58306),
        (113.098, 0.79, None),
        (-185.957, 2.27, 1.51633),
        (-28.408, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710931B1/example-3")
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
