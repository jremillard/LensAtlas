"""Zoom lens, 6 elements, 38.07 to 74.99 mm, f/4.5 to 8.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (9.72, 12.0123),
    2: (5.46, 26.991605),
    3: (2.75, 45.813132),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001256, 5.853e-07, 1.364e-08, 0.0),
    9: (0.0, 5.883e-05, 4.94e-07, -4.704e-09, 4.225e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (14.25, 1.37, 1.516016),  # 1
        (18.84, 0.87, None),
        (-73.92, 1.0, 1.696797),
        (330.3, 4.13, None),
        (58.61, 1.0, 1.805181),  # 5
        (16.68, 0.96, None),
        (19.16, 3.08, 1.570989),
        (-12.43, d8, None),
        (-37.22, 2.37, 1.58306),
        (-23.96, 4.89, None),  # 10
        (-10.27, 1.31, 1.729157),
        (-49.74, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757556A/example-4")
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
