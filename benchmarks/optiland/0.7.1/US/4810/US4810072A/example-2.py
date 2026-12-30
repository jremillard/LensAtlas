"""Zoom lens, 12 elements, 29 to 48.4 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20, d21, d24
    1: (30.88, 0.05, 2.5, 35.89321),
    2: (9.781, 6.027, 11.521, 35.94434),
}

ASPHERES = {  # surface: K, A4, A6
    20: (0.0, 1.7506e-06, -1.5367e-08),
}  # fmt: skip


def rows(d8, d20, d21, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (94.22, 3.83, 1.60311),  # 1
        (-543.62, 0.12, None),
        (273.38, 1.89, 1.834),
        (20.99, 6.43, None),
        (-312.07, 1.53, 1.7725),  # 5
        (50.62, 2.38, None),
        (36.16, 3.77, 1.84666),
        (248.23, d8, None),
        (27.87, 3.57, 1.6516),
        (1550.26, 1.53, None),  # 10
        (INF, 0.82, None),
        (27.8, 3.06, 1.60311),
        (44.04, 0.12, None),
        (18.94, 3.06, 1.60311),
        (38.06, 1.36, None),  # 15
        (-321.87, 1.43, 1.84666),
        (26.07, 1.56, 1.834),
        (15.86, 2.45, None),
        (59.27, 2.96, 1.6825),
        (-38.61, d20, None),  # 20
        (INF, d21, None),
        (-106.97, 1.3, 1.7859),
        (108.72, 4.0, 1.53172),
        (-56.33, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810072A/example-2")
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
print(json.dumps(out))
