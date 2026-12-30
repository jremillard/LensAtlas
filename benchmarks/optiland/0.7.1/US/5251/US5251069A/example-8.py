"""Zoom lens, 12 elements, 10 to 40 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d11, d13, d23
    1: (1.0, 24.85, 1.0, 4.14647),
    2: (15.21, 1.0, 10.67, 4.142069),
    3: (24.89, 1.0, 0.98, 4.14557),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-2.358, -0.00046588125, -1.9610156e-05, 2.2914219e-07, -2.0033789e-08),
    23: (-0.8667, -0.0005349825, -1.4864906e-05, -7.6494844e-07, 9.8121094e-09),
}  # fmt: skip


def rows(d5, d11, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (84.599, 1.0, 1.80518),  # 1
        (39.34, 7.0, 1.62041),
        (-685.764, 0.1, None),
        (37.832, 4.7, 1.6583),
        (144.178, d5, None),  # 5
        (901.443, 1.0, 1.7725),
        (11.335, 3.77, None),
        (-68.435, 1.0, 1.7725),
        (29.457, 0.0, None),
        (18.251, 2.8, 1.80518),  # 10
        (243.228, d11, None),
        (-18.903, 1.0, 1.80518),
        (-23.741, d13, None),
        (14.625, 2.0, 1.7725),
        (-78.864, 6.6, None),  # 15
        (-9.569, 1.0, 1.80518),
        (49.906, 0.35, None),
        (-663.895, 3.0, 1.7725),
        (-13.6, 0.0, None),
        (20.299, 3.0, 1.6968),  # 20
        (-86.82, 10.66, None),
        (12.131, 2.0, 1.49176),
        (11.433, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-8")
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
